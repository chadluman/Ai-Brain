#!/usr/bin/env python3
"""Zero-dependency validator for Chad Luman's Ai-Brain knowledge vault.

Uses only the Python 3 standard library. Exits 0 on pass and 1 on failure.
"""

from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path
from urllib.parse import unquote

REPO_ROOT = Path(__file__).resolve().parent.parent
VAULT_ROOT = REPO_ROOT / "Ai Second Brain"
SKILLS_ROOT = VAULT_ROOT / "30-Skills"
SKILLS_MAP_PATH = SKILLS_ROOT / "Skills Map.md"
README_PATH = REPO_ROOT / "README.md"
VAULT_MAP_PATH = VAULT_ROOT / "00-System" / "Vault Map.md"
BOOTSTRAP_REVIEW_PATH = (
    VAULT_ROOT / "20-Catalog" / "Reviews" / "Bootstrap Skills Review.md"
)
AGENTS_PATH = REPO_ROOT / "AGENTS.md"

AGENTS_MAX_LINES = 200
NAME_MAX_LEN = 64
DESC_MAX_LEN = 1024
DESC_TARGET_LEN = 300

FENCE_RE = re.compile(r"^\s*(\x60{3,}|~{3,})")
CONFLICT_RE = re.compile(r"^(<{7}(?:\s|$)|={7}$|>{7}(?:\s|$))")
# Match Markdown links (excluding image embeds starting with '!')
MD_LINK_RE = re.compile(
    r"(?<!!)\[[^\]]*\]\((<[^>]+>|[^()\s]+(?:\([^()]*\)[^()\s]*)*)(?:\s+(?:\"[^\"]*\"|'[^']*'))?\)"
)
INLINE_CODE_RE = re.compile(r"(\x60+)(?:(?!\1).)*?\1")
BOOTSTRAP_ROW_RE = re.compile(
    r"^\|\s*\x60([^\x60]+)\x60\s*\|\s*([0-9,]+)\s*\|\s*\x60([0-9A-Fa-f]{64})\x60\s*\|$"
)


def rel(path: Path) -> str:
    try:
        return path.relative_to(REPO_ROOT).as_posix()
    except ValueError:
        return path.as_posix()


def iter_markdown_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for path in sorted(root.rglob("*.md")):
        if ".git" in path.parts:
            continue
        files.append(path)
    return files


def unquote_yaml_scalar(raw: str) -> str:
    val = raw.strip()
    if len(val) >= 2 and val[0] == '"' and val[-1] == '"':
        inner = val[1:-1]
        inner = (
            inner.replace(r"\\", "\x00")
            .replace(r'\"', '"')
            .replace(r"\n", "\n")
            .replace(r"\t", "\t")
            .replace("\x00", "\\")
        )
        return inner
    if len(val) >= 2 and val[0] == "'" and val[-1] == "'":
        return val[1:-1].replace("''", "'")
    return val


def parse_bootstrap_checksums(
    review_path: Path, errors: list[str]
) -> dict[str, tuple[int, str]]:
    """Parse '## Complete Local Adaptation Inventory' from Bootstrap Skills Review.md."""
    checksums: dict[str, tuple[int, str]] = {}
    if not review_path.is_file():
        errors.append(f"{rel(review_path)}: missing Bootstrap 6 review record")
        return checksums

    lines = review_path.read_text(encoding="utf-8").splitlines()
    in_section = False
    for line in lines:
        if line.startswith("## "):
            in_section = line.strip() == "## Complete Local Adaptation Inventory"
            continue
        if not in_section:
            continue
        m = BOOTSTRAP_ROW_RE.match(line.strip())
        if m:
            local_rel = m.group(1).strip()
            expected_bytes = int(m.group(2).replace(",", ""))
            expected_sha = m.group(3).lower()
            checksums[local_rel] = (expected_bytes, expected_sha)

    if not checksums:
        errors.append(
            f"{rel(review_path)}: failed to parse any checksums from "
            "'## Complete Local Adaptation Inventory'"
        )
    return checksums


def check_bootstrap_checksums(
    checksums: dict[str, tuple[int, str]], errors: list[str]
) -> int:
    verified = 0
    for local_rel, (expected_bytes, expected_sha) in sorted(checksums.items()):
        target = VAULT_ROOT / local_rel
        if not target.is_file():
            errors.append(
                f"{rel(target)}: missing checksummed Bootstrap 6 file "
                f"(recorded in {rel(BOOTSTRAP_REVIEW_PATH)})"
            )
            continue
        data = target.read_bytes()
        actual_bytes = len(data)
        actual_sha = hashlib.sha256(data).hexdigest().lower()
        if actual_bytes != expected_bytes or actual_sha != expected_sha:
            errors.append(
                f"{rel(target)}: Bootstrap 6 checksum mismatch "
                f"(expected {expected_bytes} bytes / {expected_sha}, "
                f"got {actual_bytes} bytes / {actual_sha})"
            )
        else:
            verified += 1
    return verified


def check_skills(
    bootstrap_slugs: set[str], errors: list[str], warnings: list[str]
) -> list[str]:
    if not SKILLS_ROOT.is_dir():
        errors.append(f"{rel(SKILLS_ROOT)}: skills directory not found")
        return []

    slugs: list[str] = []
    key_re = re.compile(r"^([A-Za-z0-9_-]+):(.*)$")
    for entry in sorted(SKILLS_ROOT.iterdir()):
        if not entry.is_dir() or entry.name.startswith("."):
            continue
        slug = entry.name
        skill_md = entry / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"{rel(entry)}: skill folder is missing SKILL.md")
            continue
        slugs.append(slug)

        # 1. Strict SKILL.md YAML frontmatter
        text = skill_md.read_text(encoding="utf-8")
        lines = text.splitlines()
        if not lines or lines[0].strip() != "---":
            errors.append(f"{rel(skill_md)}:1: missing opening '---' YAML frontmatter")
        else:
            close_idx = None
            for idx in range(1, len(lines)):
                if lines[idx].strip() == "---":
                    close_idx = idx
                    break
            if close_idx is None:
                errors.append(f"{rel(skill_md)}:1: missing closing '---' YAML frontmatter")
            else:
                fm_lines = lines[1:close_idx]
                keys: dict[str, tuple[int, str]] = {}
                for offset, raw_line in enumerate(fm_lines, start=2):
                    if not raw_line.strip():
                        continue
                    if raw_line[0].isspace():
                        errors.append(
                            f"{rel(skill_md)}:{offset}: multi-line/indented YAML frontmatter "
                            "is not allowed (keep name and description single-line)"
                        )
                        continue
                    km = key_re.match(raw_line)
                    if not km:
                        errors.append(
                            f"{rel(skill_md)}:{offset}: malformed frontmatter line: {raw_line!r}"
                        )
                        continue
                    k = km.group(1)
                    v_raw = km.group(2).strip()
                    if k in keys:
                        errors.append(
                            f"{rel(skill_md)}:{offset}: duplicate frontmatter key '{k}'"
                        )
                        continue
                    if k == "description" and v_raw in ("|", "|-", "|+", ">", ">-", ">+"):
                        errors.append(
                            f"{rel(skill_md)}:{offset}: description must be single-line "
                            f"(found block scalar {v_raw!r})"
                        )
                    keys[k] = (offset, v_raw)

                expected_keys = {"name", "description"}
                found_keys = set(keys.keys())
                if found_keys != expected_keys:
                    missing = sorted(expected_keys - found_keys)
                    extra = sorted(found_keys - expected_keys)
                    parts = []
                    if missing:
                        parts.append(f"missing={missing}")
                    if extra:
                        parts.append(f"extra={extra}")
                    errors.append(
                        f"{rel(skill_md)}:1: frontmatter must contain strictly "
                        f"name and description ({', '.join(parts)})"
                    )
                else:
                    name_line, name_raw = keys["name"]
                    desc_line, desc_raw = keys["description"]
                    name_val = unquote_yaml_scalar(name_raw)
                    desc_val = unquote_yaml_scalar(desc_raw)

                    if not name_val:
                        errors.append(f"{rel(skill_md)}:{name_line}: empty 'name'")
                    elif name_val != slug:
                        errors.append(
                            f"{rel(skill_md)}:{name_line}: frontmatter name {name_val!r} "
                            f"does not match folder slug {slug!r}"
                        )
                    if len(name_val) > NAME_MAX_LEN:
                        errors.append(
                            f"{rel(skill_md)}:{name_line}: name length {len(name_val)} "
                            f"exceeds {NAME_MAX_LEN}"
                        )

                    if not desc_val:
                        errors.append(f"{rel(skill_md)}:{desc_line}: empty 'description'")
                    elif len(desc_val) > DESC_MAX_LEN:
                        errors.append(
                            f"{rel(skill_md)}:{desc_line}: description length "
                            f"{len(desc_val)} exceeds {DESC_MAX_LEN}"
                        )
                    elif len(desc_val) > DESC_TARGET_LEN:
                        msg = (
                            f"{rel(skill_md)}:{desc_line}: description length "
                            f"{len(desc_val)} exceeds {DESC_TARGET_LEN} chars"
                        )
                        if slug in bootstrap_slugs:
                            warnings.append(f"{msg} (checksummed Bootstrap 6 skill; exempted)")
                        else:
                            errors.append(msg)

        # 2. Wrapper note & ![[SKILL.md]] embed check
        wrappers = [
            p
            for p in sorted(entry.iterdir())
            if p.is_file() and p.suffix == ".md" and p.name != "SKILL.md"
        ]
        if not wrappers:
            errors.append(
                f"{rel(entry)}: missing Title Case wrapper .md note embedding ![[SKILL.md]]"
            )
        else:
            has_valid_wrapper = False
            for w in wrappers:
                stem = w.stem
                starts_upper = bool(stem) and stem != slug and any(ch.isupper() for ch in stem)
                w_text = w.read_text(encoding="utf-8")
                if starts_upper and "![[SKILL.md]]" in w_text:
                    has_valid_wrapper = True
                    break
            if not has_valid_wrapper:
                names = ", ".join(w.name for w in wrappers)
                errors.append(
                    f"{rel(entry)}: no Title Case wrapper note embeds ![[SKILL.md]] "
                    f"(found: {names})"
                )

    return slugs


def check_indexes_and_counts(disk_slugs: list[str], errors: list[str]) -> None:
    disk_set = set(disk_slugs)
    expected_count = len(disk_slugs)

    # Skills Map.md
    if not SKILLS_MAP_PATH.is_file():
        errors.append(f"{rel(SKILLS_MAP_PATH)}: missing Skills Map.md")
    else:
        sm_text = SKILLS_MAP_PATH.read_text(encoding="utf-8")
        sm_lines = sm_text.splitlines()

        headline_m = re.search(r"This vault contains \*\*(\d+) skills\*\*", sm_text)
        if not headline_m:
            errors.append(
                f"{rel(SKILLS_MAP_PATH)}: could not find 'This vault contains **N skills**'"
            )
        elif int(headline_m.group(1)) != expected_count:
            errors.append(
                f"{rel(SKILLS_MAP_PATH)}: headline skill count is {headline_m.group(1)}, "
                f"expected {expected_count}"
            )

        table_hdr_m = re.search(
            r"^## Full Skill Status Table \((\d+) Skills\)$", sm_text, re.M
        )
        if not table_hdr_m:
            errors.append(
                f"{rel(SKILLS_MAP_PATH)}: could not find '## Full Skill Status Table (N Skills)'"
            )
        elif int(table_hdr_m.group(1)) != expected_count:
            errors.append(
                f"{rel(SKILLS_MAP_PATH)}: status table heading count is {table_hdr_m.group(1)}, "
                f"expected {expected_count}"
            )

        qri_idx = next(
            (i for i, l in enumerate(sm_lines) if l.startswith("## Quick Routing Index")),
            None,
        )
        tbl_idx = next(
            (i for i, l in enumerate(sm_lines) if l.startswith("## Full Skill Status Table")),
            None,
        )
        if qri_idx is None or tbl_idx is None or tbl_idx <= qri_idx:
            errors.append(
                f"{rel(SKILLS_MAP_PATH)}: missing Quick Routing Index or Full Skill Status Table section"
            )
        else:
            qri_section = "\n".join(sm_lines[qri_idx:tbl_idx])
            tbl_section = "\n".join(sm_lines[tbl_idx:])

            qri_slugs = re.findall(
                r"\[([a-z0-9-]+)\]\(([a-z0-9-]+)/SKILL\.md\)", qri_section
            )
            qri_list: list[str] = []
            for label, target_slug in qri_slugs:
                if label != target_slug:
                    errors.append(
                        f"{rel(SKILLS_MAP_PATH)}: Quick Routing Index mismatch "
                        f"[{label}]({target_slug}/SKILL.md)"
                    )
                qri_list.append(target_slug)

            qri_dups = sorted({s for s in qri_list if qri_list.count(s) > 1})
            qri_set = set(qri_list)
            if qri_dups:
                errors.append(
                    f"{rel(SKILLS_MAP_PATH)}: duplicate slugs in Quick Routing Index: {qri_dups}"
                )
            missing_qri = sorted(disk_set - qri_set)
            extra_qri = sorted(qri_set - disk_set)
            if missing_qri:
                errors.append(
                    f"{rel(SKILLS_MAP_PATH)}: slugs missing from Quick Routing Index: {missing_qri}"
                )
            if extra_qri:
                errors.append(
                    f"{rel(SKILLS_MAP_PATH)}: extra slugs in Quick Routing Index not on disk: {extra_qri}"
                )

            tbl_list: list[str] = []
            row_slug_re = re.compile(r"^\|\s*\[[^\]]+\]\(([a-z0-9-]+)/[^)]+\.md\)\s*\|")
            for line in tbl_section.splitlines():
                rm = row_slug_re.match(line.strip())
                if rm:
                    tbl_list.append(rm.group(1))

            tbl_dups = sorted({s for s in tbl_list if tbl_list.count(s) > 1})
            tbl_set = set(tbl_list)
            if tbl_dups:
                errors.append(
                    f"{rel(SKILLS_MAP_PATH)}: duplicate slugs in Full Skill Status Table: {tbl_dups}"
                )
            missing_tbl = sorted(disk_set - tbl_set)
            extra_tbl = sorted(tbl_set - disk_set)
            if missing_tbl:
                errors.append(
                    f"{rel(SKILLS_MAP_PATH)}: slugs missing from Full Skill Status Table: {missing_tbl}"
                )
            if extra_tbl:
                errors.append(
                    f"{rel(SKILLS_MAP_PATH)}: extra slugs in Full Skill Status Table not on disk: {extra_tbl}"
                )

    # README.md skill count
    if not README_PATH.is_file():
        errors.append(f"{rel(README_PATH)}: missing README.md")
    else:
        readme_text = README_PATH.read_text(encoding="utf-8")
        rm = re.search(
            r"\|\s*Skills\s*\|\s*(\d+)\s+focused AI operating instructions\s*\|",
            readme_text,
        )
        if not rm:
            errors.append(
                f"{rel(README_PATH)}: could not find skill count row "
                "'| Skills | N focused AI operating instructions |'"
            )
        elif int(rm.group(1)) != expected_count:
            errors.append(
                f"{rel(README_PATH)}: skill count is {rm.group(1)}, expected {expected_count}"
            )

    # Vault Map.md skill count
    if not VAULT_MAP_PATH.is_file():
        errors.append(f"{rel(VAULT_MAP_PATH)}: missing Vault Map.md")
    else:
        vm_text = VAULT_MAP_PATH.read_text(encoding="utf-8")
        vm = re.search(r"\b(\d+)\s+skills currently present\b", vm_text)
        if not vm:
            errors.append(
                f"{rel(VAULT_MAP_PATH)}: could not find 'N skills currently present'"
            )
        elif int(vm.group(1)) != expected_count:
            errors.append(
                f"{rel(VAULT_MAP_PATH)}: skill count is {vm.group(1)}, expected {expected_count}"
            )


def check_links_and_conflicts(
    md_files: list[Path], errors: list[str]
) -> tuple[int, int]:
    total_links = 0
    scheme_re = re.compile(r"^[a-z][a-z0-9+.-]*:")
    for md_path in md_files:
        text = md_path.read_text(encoding="utf-8")
        in_fence = False
        fence_char = ""
        fence_len = 0

        for lineno, line in enumerate(text.splitlines(), start=1):
            fm = FENCE_RE.match(line)
            if fm:
                marker = fm.group(1)
                if not in_fence:
                    in_fence = True
                    fence_char = marker[0]
                    fence_len = len(marker)
                elif marker[0] == fence_char and len(marker) >= fence_len:
                    in_fence = False
                    fence_char = ""
                    fence_len = 0
                continue

            if in_fence:
                continue

            # 5. Merge conflict markers outside fenced code blocks
            if CONFLICT_RE.match(line):
                errors.append(
                    f"{rel(md_path)}:{lineno}: git merge conflict marker found: {line.strip()!r}"
                )

            # 4. Relative Markdown links outside code blocks & inline code
            scrubbed = INLINE_CODE_RE.sub("", line)
            for lm in MD_LINK_RE.finditer(scrubbed):
                raw_target = lm.group(1).strip()
                if raw_target.startswith("<") and raw_target.endswith(">"):
                    raw_target = raw_target[1:-1].strip()
                if not raw_target or raw_target.startswith("#"):
                    continue
                if scheme_re.match(raw_target.lower()):
                    continue

                path_part = raw_target.split("#", 1)[0].split("?", 1)[0]
                if not path_part:
                    continue

                decoded = unquote(path_part)
                total_links += 1
                resolved = (md_path.parent / decoded).resolve()
                if not resolved.exists():
                    errors.append(
                        f"{rel(md_path)}:{lineno}: broken relative link -> {raw_target!r} "
                        f"(resolved: {rel(resolved)})"
                    )

    return len(md_files), total_links


def check_agents_budget(errors: list[str]) -> int:
    if not AGENTS_PATH.is_file():
        errors.append(f"{rel(AGENTS_PATH)}: missing root AGENTS.md")
        return 0
    line_count = len(AGENTS_PATH.read_text(encoding="utf-8").splitlines())
    if line_count > AGENTS_MAX_LINES:
        errors.append(
            f"{rel(AGENTS_PATH)}: {line_count} lines exceeds budget of {AGENTS_MAX_LINES} lines"
        )
    return line_count


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    checksums = parse_bootstrap_checksums(BOOTSTRAP_REVIEW_PATH, errors)
    bootstrap_slugs = {
        parts[1]
        for local_rel in checksums
        for parts in [local_rel.split("/")]
        if len(parts) == 3 and parts[0] == "30-Skills" and parts[2] == "SKILL.md"
    }

    verified_checksums = check_bootstrap_checksums(checksums, errors)
    disk_slugs = check_skills(bootstrap_slugs, errors, warnings)
    check_indexes_and_counts(disk_slugs, errors)
    md_files = iter_markdown_files(REPO_ROOT)
    checked_files, checked_links = check_links_and_conflicts(md_files, errors)
    agents_lines = check_agents_budget(errors)

    print("Ai-Brain Vault Validation Summary")
    print(f"  Skills validated:          {len(disk_slugs)}")
    print(f"  Bootstrap 6 checksums:     {verified_checksums}/{len(checksums)} verified")
    print(f"  Markdown files scanned:    {checked_files}")
    print(f"  Relative links verified:   {checked_links}")
    print(f"  AGENTS.md line budget:     {agents_lines}/{AGENTS_MAX_LINES}")
    print(f"  Warnings:                  {len(warnings)}")
    print(f"  Errors:                    {len(errors)}")

    if warnings:
        print("\nWarnings:")
        for w in warnings:
            print(f"  [WARN] {w}")

    if errors:
        print("\nErrors:")
        for e in errors:
            print(f"  [FAIL] {e}")
        return 1

    print("\nPASS: all vault validation checks succeeded.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
