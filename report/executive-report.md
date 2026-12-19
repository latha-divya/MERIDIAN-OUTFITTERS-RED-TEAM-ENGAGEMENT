# Meridian Outfitters
## Executive Security Assessment Report

**Project:** Phase 1.5 – Social Engineering Red Team Engagement  
**Prepared by:** K. Ashasree, Lead Operator  
**Date:** 19 December 2026  
**Environment:** Authorized local cybersecurity training lab

## 1. Executive Summary

This engagement assessed social-engineering risks using a fabricated laboratory target named Meridian Outfitters. The project covered reconnaissance, controlled local infrastructure, simulated campaign analysis, vishing awareness planning, and defensive recommendations. Synthetic analysis showed a higher submission rate for the Finance-themed scenario (28.3%) than the GitLab-themed scenario (8.3%). No real recipients were contacted and no real credentials were collected.

## 2. Scope and Authorization

The engagement was conducted as an instructional cybersecurity exercise against a fabricated laboratory target.

**In-scope local assets:**
- Meridian target: 127.0.0.1:8081
- GoPhish: 127.0.0.1:3333 and 127.0.0.1:8080
- MailHog SMTP: 127.0.0.1:1025
- MailHog Web UI: 127.0.0.1:8025

**Out-of-scope assets:**
- Real people and organizations.
- Real email accounts and domains.
- Public services and systems not explicitly authorized.

All testing was restricted to the local laboratory environment. The fictional domain was `target.se-lab.test`. HALT-MERIDIAN was the emergency stop phrase. No activity was permitted to leave 127.0.0.1.

## 3. Methodology

**Days 1–2 – Authorization and infrastructure:** The Rules of Engagement and laboratory scope were documented. The local Meridian target, GoPhish and MailHog infrastructure were prepared and checked.

**Days 3–4 – Reconnaissance:** Local target information was reviewed using reconnaissance methods. The project documented discovered assets and employee personas, excluded a former employee, and prepared a redacted operator dossier.

**Days 5–6 – Pretexts and campaign preparation:** Social-engineering pretexts were developed and assessed. The local GoPhish email profile and recipient-scope documentation were prepared for controlled testing through MailHog.

**Days 7–8 – Campaign modelling and analytics:** Campaign activity was documented using local test evidence and synthetic datasets. Two synthetic groups of 60 records each were analysed and compared using a funnel chart and a two-proportion z-test.

**Day 9 – Vishing awareness:** A vishing awareness playbook, call-flow decision process and kill-chain diagram were prepared. These materials describe defensive awareness and response planning.

**Day 10 – Reporting and teardown:** The executive report, remediation matrix and data-destruction verification record were prepared. The laboratory containers were stopped and removed.

## 4. Findings

1. **Finance-themed lure had a higher synthetic submission rate.** The synthetic dataset recorded 17 submissions from 60 records (28.3%) for Lure A and 5 from 60 records (8.3%) for Lure B. This is a simulated result, not evidence of real employee behaviour. **Severity: Medium.**

2. **Sender and link inspection are important defensive practices.** Deceptive messages can encourage users to interact with untrusted links. **Severity: Medium.**

3. **Unexpected payment or account-change requests require independent verification.** Such requests should be checked through a separate trusted channel. **Severity: High.**

4. **Unexpected phone requests require caution.** Employees should avoid disclosing information during unverified calls and report suspicious requests. **Severity: Medium.**

5. **Account and access controls remain important safeguards.** Multi-factor authentication and least-privilege access help reduce account and information exposure risks. **Severity: High.**

These findings are based on the documented laboratory exercise and defensive observations. Synthetic campaign results must not be interpreted as real-world user behaviour.

## 5. Analytics
### Day 8 Funnel Chart

![Day 8 Synthetic A/B Funnel Chart](../analysis/funnel.png)

### A/B Test Verdict

See the complete statistical verdict in `analysis/ab-verdict.md`.

The analysis found a statistically significant difference in the synthetic submission rates (z = 2.83). The results are limited to the simulated dataset.

## 6. Remediation

The remediation matrix is maintained in `report/remediation.md`. It records each documented risk, its potential impact, a concrete defensive control and its priority.

Key recommendations include:
- Provide regular security awareness training.
- Verify unexpected payment and account-change requests through a separate trusted channel.
- Teach users to inspect sender addresses and links.
- Report suspicious emails and phone requests to the security team.
- Enable multi-factor authentication.
- Apply least-privilege access and review permissions.
- Maintain email filtering, endpoint monitoring and security logging.

## 7. ATT&CK Appendix

The Day 9 defensive kill-chain diagram is available at `vishing/killchain.png`. Its editable source is `vishing/killchain.dot`.

The project maps the following MITRE ATT&CK techniques for defensive awareness:

| Technique ID | Technique name | Project context |
|---|---|---|
| T1592 | Gather Victim Host Information | Reconnaissance threat model |
| T1595 | Active Scanning | Reconnaissance threat model |
| T1589.003 | Employee Names | Identity information risk |
| T1566.002 | Spearphishing Link | Simulated email threat |
| T1598.004 | Spearphishing Voice | Vishing awareness scenario |
| T1204.001 | Malicious Link | Simulated link interaction |
| T1566.001 | Spearphishing Attachment | Local email simulation |
| T1078 | Valid Accounts | Fabricated laboratory accounts |

These are technique mappings in the project scope and threat model. They do not mean that all techniques were executed against real users or systems.

The kill-chain diagram, vishing playbook and call-flow documentation support defensive awareness, independent verification, stopping suspicious interactions and reporting them.
