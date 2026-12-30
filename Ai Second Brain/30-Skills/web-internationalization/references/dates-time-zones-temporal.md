---
status: draft
owner: vault-owner
created: 2026-12-30
last_verified: 2026-12-30
review_by: 2027-03-30
risk: R0
tags: [skill, reference, internationalization, dates, time-zones, javascript, temporal]
sources:
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/from
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/toZonedDateTime
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/add
  - https://github.com/tc39/proposal-temporal/blob/main/README.md
  - https://nodejs.org/en/blog/release/v26.0.0
---


# Dates, Time Zones, and JavaScript Temporal

Verified 2026-12-30. Use with [Web Internationalization](../SKILL.md), [Relational Data Modeling](../../relational-data-modeling/SKILL.md), or [API Contract Design](../../api-contract-design/SKILL.md) when designing date, time, scheduling, or time-zone behavior for web or mobile apps.

## Compatibility

- MDN lists [Temporal](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal) as **Baseline 2026, Newly available**, since December 2026: it works in the latest browsers, but may not work in older devices or browsers, and some parts may have varying support.
- The [TC39 Temporal proposal](https://github.com/tc39/proposal-temporal/blob/main/README.md) is Stage 4.
- [Node.js 26.0.0](https://nodejs.org/en/blog/release/v26.0.0) (2026-05-05) enabled Temporal by default. Do not infer support in earlier Node.js lines, serverless runtimes, or mobile JavaScript engines; check each actual target.
- Before using Temporal directly, check the project's minimum browsers, mobile engines, and server. If any target lacks it, keep the existing reviewed date handling or evaluate a polyfill through the normal dependency review. Do not rewrite working date code solely because Temporal is now available.

## Choose a representation

| Meaning | Example | Temporal type |
|---|---|---|
| A unique moment | Audit event, message sent, token expiry | `Temporal.Instant` |
| A calendar date without a time | Birthday, holiday, date-only due date | `Temporal.PlainDate` |
| A wall-clock time without a date | Daily alarm setting | `Temporal.PlainTime` |
| A local date and time whose zone is not yet chosen | User input before selecting a zone | `Temporal.PlainDateTime` |
| A moment tied to a named time zone | Scheduled meeting in `America/Chicago` | `Temporal.ZonedDateTime` |
| A difference or amount of time | Retry delay, subscription length | `Temporal.Duration` |

`Temporal.PlainYearMonth` and `Temporal.PlainMonthDay` cover partial dates such as a billing month or a recurring anniversary.

## Decision rules

- Retain the original meaning of the value. For a future recurring appointment or daily alarm, store the local date or time and the named time zone; a single UTC instant cannot preserve every such case. Adding one calendar day to a zoned date-time follows the local clock and adjusts for daylight saving; for example, MDN shows a day spanning 25 hours. Adding a time duration instead adds real-world elapsed time. See [ZonedDateTime.add()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/add). Decide whether a requirement means "one day later" or "24 hours later".
- Define daylight-saving behavior for user input. When converting a local date-time to a zoned one, [toZonedDateTime()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/toZonedDateTime) defaults to `disambiguation: "compatible"`: a skipped time moves forward, and a repeated time uses the earlier occurrence. Use `"reject"` to ask the user to choose, or explicitly choose `"earlier"` or `"later"` where the product requires it.
- Validate user and API input strictly. [PlainDate.from()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/from) defaults to `overflow: "constrain"` for object input, which clamps out-of-range components. Use `overflow: "reject"` when an invalid date should produce an error rather than silently changing.
- Temporal objects represent distinct meanings; compare values with the type's `equals` or `compare` methods. Define API and database formats explicitly in the contract, including whether a field is a date, an instant, or a local time plus zone, and store canonical values separately from localized display.
- Billing periods, monthly deadlines, and month-end arithmetic need a documented end-of-month rule. MDN notes that adding one month to 2024-08-31 by default yields 2024-09-30.

The storage and API guidance above extends the project's existing data-modeling boundary; the choice of database column types remains project-specific.

## Tests

Use synthetic data and run tests in at least two host time zones. Cover leap day, month-end, year boundaries, both daylight-saving transitions, repeated and skipped local times, a date-only value near midnight, time-zone changes by a traveling user, serialization round trips between client and server, and every minimum supported runtime.

## Sources

| Source | Publisher | Version or date | Use |
|---|---|---|---|
| [Temporal](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal) | MDN Web Docs | Living page | Types and Baseline status |
| [Temporal.PlainDate.from()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/from), [Temporal.PlainDateTime.toZonedDateTime()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/toZonedDateTime), [Temporal.ZonedDateTime.add()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/add) | MDN Web Docs | Living pages | Validation, disambiguation, arithmetic |
| [TC39 proposal-temporal](https://github.com/tc39/proposal-temporal/blob/main/README.md) | TC39 | Living repository README | Standardization status |
| [Node.js 26.0.0 (Current)](https://nodejs.org/en/blog/release/v26.0.0) | Node.js | 2026-05-05 | Server runtime availability |

Verified 2026-12-30 through direct reads of the MDN pages and search-index excerpts of the TC39 and Node.js pages. MDN states that portions of its content are available under a Creative Commons license. This note summarizes and links only; no runtime test was performed for this note.
