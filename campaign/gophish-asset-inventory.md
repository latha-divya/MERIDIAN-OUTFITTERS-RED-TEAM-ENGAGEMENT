# GoPhish Asset Inventory — Meridian Lab

## 1. Sending Profile
- Profile name: MailHog-Sink
- Interface: SMTP
- SMTP host: mailhog:1025
- Sender: security@target.se-lab.test
- Test email: Successfully delivered to local MailHog
- Status: Saved and verified

## 2. Recipient Scope
- Source: osint/targets.json
- Authorized lab personas: 5
- Documentation: campaign/recipient-scope.md
- Excluded persona: Rohan Vance

## 3. Local Infrastructure
- GoPhish admin: https://127.0.0.1:3333
- MailHog inbox: http://127.0.0.1:8025
- SMTP: mailhog:1025
- Email delivery restricted to local MailHog

## 4. Safety Restrictions
- No real-world email delivery.
- No deceptive campaign launch.
- No credential-harvesting pages.
- No password collection.
- Training content must clearly display LAB SIMULATION.

## 5. Verification
- GoPhish dashboard access: Verified
- MailHog SMTP test: Successful
- Sending profile: Saved
- Recipient scope: Documented and verified

## 6. Guide Difference
The Day 6 guide lists Nadia Harper, while osint/targets.json lists Omar Reyes.
The existing project data was retained without modification.
