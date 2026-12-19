# Day 7 Execution Log

## Scope
Local lab campaign delivery and offline synthetic-data validation.

## Completed
- Generated and retained modeled-events-A.csv and modeled-events-B.csv.
- Verified both CSV headers and sample records.
- Counted records and event types in both synthetic datasets.
- Launched GoPhish Campaign-A and Campaign-B using the local MailHog-Sink.
- Verified 5 Email Sent recipients in Campaign-A.
- Verified 5 Email Sent recipients in Campaign-B.
- Verified 10 campaign messages in MailHog.

## Synthetic Validation Results
- Modeled Events A: 60 synthetic recipients.
- A: 52 opened, 33 clicked, 17 submitted-data events.
- Modeled Events B: 60 synthetic recipients.
- B: 42 opened, 23 clicked, 5 submitted-data events.

## Safety and Execution Notes
- Original trainer-supplied five-person behavior-plan.csv was unavailable.
- Per-person open, click, and submit actions were not performed.
- No credentials or submitted values were collected.
- No external email delivery was performed.
- Modeled addresses use the @modeled.local domain.

## Status
Both local campaigns launched and email delivery verified.
Raw event CSV exports are complete; per-person behavior execution remains incomplete.

## Raw Event Export Verification
- Exported Campaign-A raw events to live-A.csv: one Campaign Created and five Email Sent events.
- Exported Campaign-B raw events to live-B.csv: one Campaign Created and five Email Sent events.
- Both exports contain six lines, including the header.
- No open, click, or submission events were recorded.
- Per-person behavior execution remains incomplete because the original trainer-supplied five-row behavior plan was unavailable.
