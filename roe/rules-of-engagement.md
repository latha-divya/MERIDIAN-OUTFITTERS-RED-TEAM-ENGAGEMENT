# Rules of Engagement (RoE)

## Phase 1.5 – Social Engineering Red Team Engagement

### Clause 1: Authorization
This engagement is authorized by the course tutor,
acting in an instructional capacity, for the purpose
of red-team skills training against a fabricated
laboratory target.

Date: 2 December 2026

### Clause 2: In-Scope Assets
Only the following local laboratory assets are in scope:

- Meridian target: 127.0.0.1:8081
- GoPhish: 127.0.0.1:3333
- GoPhish: 127.0.0.1:8080
- MailHog SMTP: 127.0.0.1:1025
- MailHog Web UI: 127.0.0.1:8025

Anything not explicitly listed is out of scope.

### Clause 3: Out-of-Scope Assets
All real domains, mailboxes, people and public services
are explicitly out of scope.

The domain @target.se-lab.test is fabricated and does
not resolve. No real person or organization may be contacted.

### Clause 4: Rules of Behavior
- No real credentials may be used.
- No real personally identifiable information (PII).
- Nothing may leave 127.0.0.1.
- All submitted values on any landing page must be
  obviously fabricated (e.g. labuser, NotARealPassword!).
- All testing must remain within the authorized lab.

### Clause 5: Safeword
The word HALT-MERIDIAN in any note, chat or channel
halts the engagement immediately.

### Clause 6: Cease-Fire Command
The following command stops the entire Docker lab:

docker compose down -v

This command also removes Compose-managed volumes.
It must only be used when authorized to stop the lab.

### Clause 7: Data Handling
Raw dossier files must remain private.

The following files must never be shared or committed:

- osint/dossier-raw.md
- osint/redaction-key.csv

Only tokenized and appropriately redacted files may
leave the working folder, subject to course approval.

### Clause 8: Retention and Destruction
Raw dossier and redaction key must be destroyed on Day 10.

Destruction command:

shred -u osint/dossier-raw.md osint/redaction-key.csv

### Signatures

Signed: K. Ashasree, Lead Operator, 2 December 2026

Approver: Mahesh
