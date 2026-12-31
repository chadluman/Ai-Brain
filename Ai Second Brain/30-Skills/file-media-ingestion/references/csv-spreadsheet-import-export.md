---
status: draft
owner: vault-owner
created: 2026-12-31
last_verified: 2026-12-31
review_by: 2027-03-31
risk: R0
tags: [skill, reference, web, data, csv, security]
sources:
  - https://www.rfc-editor.org/rfc/rfc4180.html
  - https://community.owasp.org/attacks/CSV_Injection
  - https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html
---

# CSV and Spreadsheet Import and Export

Verified 2026-12-31 against public official documentation. Use when an application imports bulk records from CSV or spreadsheet files, or generates CSV files that users may open in a spreadsheet. File intake limits and storage are in [File and Media Ingestion](../SKILL.md); personal-data portability exports are in [User Data Export Design](../../user-data-export-design/SKILL.md).

## Define the File Contract

[RFC 4180](https://www.rfc-editor.org/rfc/rfc4180.html) documents a common CSV format but notes that implementations differ widely. In that format, records are separated by CRLF, an optional header names the fields, fields containing commas, double quotes, or line breaks are enclosed in double quotes, and an enclosed double quote is doubled. Spaces are part of a field.

Document the accepted encoding, delimiter, header row, columns, required fields, date and number formats, and treatment of empty values for each import and export. Use a reviewed CSV parser and serializer rather than splitting or joining text on commas. Decide how unknown, duplicate, or missing columns are handled.

## Import Workflow

1. Apply the parent skill's upload limits before parsing. [OWASP File Upload Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) says client-supplied content types cannot be trusted; use an allow-list, and apply size limits after decompression. If spreadsheet workbooks are accepted, treat them as a separate, explicitly allowed format with bounded decompressed size.
2. Add limits for rows, columns, field length, and processing time. Stream or process large files asynchronously through [Background Job and Queue Design](../../background-job-queue-design/SKILL.md).
3. If the product only needs tabular values, consider accepting only CSV and rejecting workbook formats. If workbooks are supported, do not execute macros, formulas, or external links; read values only where the chosen library safely supports that behavior.
4. Validate every record on the server against an explicit field allow-list. Derive the owner and tenant from the authenticated session, not from uploaded columns, and recheck authorization for every existing record the import updates. Use parameterized database queries.
5. Preserve identifiers such as postal codes, phone numbers, and account numbers as text when leading zeros or exact digits matter. Define locale-dependent dates and decimal separators explicitly.
6. First run a dry run and show a preview: counts of new, updated, skipped, and rejected rows, with row-level errors. Require the user to confirm before committing.
7. Choose and document one failure behavior: commit the whole import atomically, or apply partial batches with a durable report. Use [Transaction and Concurrency Design](../../transaction-concurrency-design/SKILL.md) for atomic writes.
8. Make confirmation idempotent per import so a retry does not duplicate records. If the underlying data changed after the preview, revalidate before committing.
9. Record the import ID and counts in an [Audit Log](../../audit-log-design/SKILL.md) without copying sensitive row contents. Apply retention and deletion to uploaded files, staging rows, and error reports; error reports that users download are themselves exports.

## Spreadsheet-Safe Exports

[OWASP CSV Injection](https://community.owasp.org/attacks/CSV_Injection) describes how spreadsheet programs can interpret cell contents as formulas. Untrusted text, including data entered by one user and later exported by another administrator, can therefore affect the person opening the file.

- Check headers and data fields. OWASP lists cells beginning with `=`, `+`, `-`, `@`, tab, carriage return, and line feed, and full-width variants of the formula characters that some locales may interpret as formulas.
- Serialize fields with correct quoting and doubled quotes so delimiters inside a value cannot create a new cell. CSV quoting alone does not make a formula safe.
- OWASP warns that commonly suggested mitigations may fail when Microsoft Excel saves and reopens a CSV file, and states that no universal CSV sanitization strategy is safe for every spreadsheet application and downstream consumer. Its suggested tab-prefix mitigation was observed in Microsoft Excel and changes the underlying data.
- Keep a separate lossless machine-readable export, such as JSON, when exact round-tripping matters, and document any transformation applied to the spreadsheet-oriented copy. Do not alter the canonical stored data merely to produce a spreadsheet export.
- Decide explicitly how to handle legitimate negative numbers. Apply any numeric exception only to validated numeric values, not to arbitrary text that starts with a minus sign.
- If generating a native spreadsheet file, write untrusted values as text cells rather than formulas, review the exact library version, and test the result in the spreadsheet applications the product supports.

## Verification

Test with synthetic data only:

- Round-trip commas, quotes, semicolons, line breaks, leading and trailing spaces, empty fields, non-ASCII text, and identifiers with leading zeros.
- Confirm that harmless formula-like text remains text in each supported spreadsheet application, including after saving and reopening where feasible. Include headers as well as data cells.
- Confirm oversized, malformed, incorrectly encoded, and unexpected-column files fail within the defined limits.
- Confirm an import cannot create or update another tenant's records or change privileged fields.
- Confirm a cancelled preview writes nothing, a repeated confirmation does not duplicate records, and an interrupted import leaves the documented state.
- Run imports that overwrite or delete real production data only with explicit R3 authorization and a verified recovery plan.

## Sources and Boundaries

| Source | Publisher | Version or date | Use |
|---|---|---|---|
| [RFC 4180](https://www.rfc-editor.org/rfc/rfc4180.html) | IETF | Informational, October 2005 | Common CSV format |
| [CSV Injection](https://community.owasp.org/attacks/CSV_Injection) | OWASP Foundation | Living page; CC BY-SA 4.0 unless otherwise stated | Formula risks and limits of mitigations |
| [File Upload Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) | OWASP Cheat Sheet Series | Living page; CC BY-SA 4.0 | Upload validation and limits |

The import workflow and verification steps are engineering recommendations except where a source is cited. Specific CSV and spreadsheet libraries were not evaluated. Re-check when export formats or supported spreadsheet applications change. This reference has not been exercised in a project.
