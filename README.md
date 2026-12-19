# Meridian Outfitters – Red Team Social Engineering Engagement

## Project Overview

This project demonstrates a controlled cybersecurity social engineering engagement conducted in a simulated environment for Meridian Outfitters.

The project focuses on identifying social engineering risks through Open Source Intelligence (OSINT), phishing simulation, vishing scenario development, security analysis, and remediation recommendations.

All activities were performed in a controlled lab environment for educational and cybersecurity training purposes.

## Objectives

- Perform OSINT reconnaissance on the simulated organization.
- Identify potential social engineering attack surfaces.
- Develop and evaluate phishing pretexts.
- Configure a controlled phishing simulation environment.
- Analyze simulated campaign results.
- Develop a vishing playbook and attack-flow diagram.
- Identify security weaknesses and recommend remediation measures.
- Document findings in a final engagement report.

## Tools and Technologies

- **Operating System:** Ubuntu Linux (WSL)
- **Containerization:** Docker and Docker Compose
- **Phishing Simulation:** GoPhish
- **Email Testing:** MailHog
- **Programming:** Python
- **OSINT:** theHarvester and custom reconnaissance scripts
- **Analysis:** Python, CSV, Matplotlib
- **Documentation:** Markdown, Microsoft Word, PDF
- **Version Control:** Git and GitHub

## Project Structure

```text
MERIDIAN-OUTFITTERS-RED-TEAM-ENGAGEMENT/
│
├── analysis/       # Campaign analysis and visualizations
├── campaign/       # Campaign plans and simulated event data
├── evidence/       # Lab screenshots and supporting evidence
├── infra/          # Docker and lab infrastructure configuration
├── osint/          # Reconnaissance and OSINT documentation
├── pretexts/       # Social engineering pretext development
├── report/         # Final report and remediation recommendations
├── roe/            # Rules of Engagement and attack scope
├── vishing/        # Vishing playbook and attack-flow diagram
│
├── TOOLING.md
├── tooling-pip-freeze.txt
└── README.md
```

## Methodology

The engagement followed a structured methodology:

1. **Planning and Authorization:** Defined the engagement scope, objectives, and Rules of Engagement.
2. **Infrastructure Setup:** Prepared the controlled lab using Docker, GoPhish, and MailHog.
3. **OSINT Reconnaissance:** Collected and analyzed information from the simulated organization.
4. **Threat Modeling:** Identified potential social engineering risks and attack surfaces.
5. **Pretext Development:** Designed and evaluated social engineering scenarios.
6. **Phishing Simulation:** Prepared controlled phishing assets and local email testing.
7. **Campaign Analysis:** Evaluated synthetic campaign datasets and compared outcomes.
8. **Vishing Scenario:** Developed a voice-based social engineering playbook and attack-flow diagram.
9. **Security Analysis:** Documented findings and mapped relevant MITRE ATT&CK techniques.
10. **Reporting and Remediation:** Prepared the final report and recommended security improvements.

## Campaign Analysis

Two simulated campaign scenarios were evaluated using synthetic datasets.

- **Campaign A:** Finance-themed invoice verification scenario.
- **Campaign B:** Developer platform advisory scenario.

The analysis included email opens, link clicks, submission events, conversion rates, and statistical comparison.

The synthetic A/B datasets are analytical models and do not represent real employee behavior or actual credential submissions.

## Key Deliverables

- Rules of Engagement and attack scope
- OSINT reconnaissance documentation
- Threat model and pretext analysis
- Controlled GoPhish and MailHog lab configuration
- Synthetic campaign datasets
- Campaign analysis and funnel visualization
- Vishing playbook and attack-flow diagram
- Security findings and remediation recommendations
- Final engagement report in DOCX and PDF formats
- Supporting screenshots and evidence

## Ethical Considerations

This project was developed strictly for educational and authorized cybersecurity training purposes.

- Testing was restricted to the controlled lab environment.
- No real employee credentials were collected.
- No unauthorized external phishing campaigns were conducted.
- Campaign comparison datasets are synthetic.
- Local email testing used MailHog as a testing sink.
- Project evidence and documentation should be handled responsibly.

## Learning Outcomes

Through this project, practical experience was gained in:

- Linux and networking fundamentals
- Docker-based lab setup
- OSINT reconnaissance
- Social engineering assessment
- Phishing simulation tools
- Python-based security analysis
- MITRE ATT&CK mapping
- Security documentation and reporting
- Risk identification and remediation

## Disclaimer

This repository is intended solely for educational, research, and authorized cybersecurity training purposes. Do not use these techniques against systems, organizations, or individuals without explicit authorization.

---

**Project:** Meridian Outfitters – Red Team Social Engineering Engagement  
**Domain:** Cybersecurity | Red Teaming | Social Engineering  
**Purpose:** Academic and Practical Cybersecurity Training
