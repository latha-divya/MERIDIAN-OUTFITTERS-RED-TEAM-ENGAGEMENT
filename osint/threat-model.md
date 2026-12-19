
# Meridian Outfitters – OSINT Threat Model

**Date:** 12 December 2026  
**Analyst:** Asha  
**Classification:** LAB USE ONLY  
**Target:** Meridian Outfitters (authorized local lab)  
**Target URL:** http://127.0.0.1:8081

## 1. Objective

Document information exposed by the Meridian Outfitters web application through passive and limited active reconnaissance of the authorized local lab.

The purpose is to identify information-disclosure risks and understand how exposed organisational information could increase social-engineering risk.

## 2. Technical Environment

| Item | Finding |
|---|---|
| Web server | nginx |
| Application technology | PHP/7.4.29 |
| Application | Meridian-Portal/2.3.1 |
| Backend references | okta-sso, m365, postgres-14 |
| Build pipeline | gitlab-runner #4287 |
| Content author | svc-ci@gitlab.target.se-lab.test |
| Environment header | prod |

## 3. Information Sources and Findings

### 3.1 HTTP Headers

The HTTP response exposed server and application information.

- nginx web server.
- PHP version 7.4.29.
- Meridian-Portal application version 2.3.1.
- Backend technology references.
- Build pipeline and service-account information.

**Risk:** Technology and version disclosure can help an attacker understand the environment and identify areas requiring security review.

### 3.2 Robots.txt and Sitemap

The robots file exposed six restricted or interesting paths:

- /portal-admin/
- /assets/quarterly-report.pdf
- /config.php.bak
- /deploy/
- /monitoring/
- /careers/apply-legacy.html

The sitemap contained 10 URLs.

**Risk:** Publicly accessible discovery files may reveal application structure and sensitive paths. A robots.txt entry does not provide access control.

### 3.3 PDF Metadata

Three PDF documents were examined using ExifTool.

Findings:

- Finance Analyst job description author: Lena Fisher.
- SRE job description author: Nadia Harper.
- Quarterly Report author: Nadia Harper.
- SRE document last modified by: Maria Silva.
- Quarterly Report metadata references nharper-adm and svc-ci.
- Company metadata identifies Meridian Outfitters.

**Risk:** Document metadata can disclose employee identities, usernames, internal tools and organisational information.

### 3.4 Employee and Role Information

The team and about pages exposed the following role information:

| Person | Role |
|---|---|
| Priya Nair | Finance Lead |
| Omar Reyes | IT Administrator |
| Lena Fisher | HR Manager |
| Kwame Osei | Software Engineer |
| Dana Brooks | Sales |
| Marcus Webb | CFO |

The reconnaissance script returned nine entries. Three were non-person records or false positives. The six names above are the likely employee/persona records identified.

**Risk:** Public role information can make impersonation attempts more convincing.

### 3.5 Email Address Pattern

The lab pages exposed addresses using:

firstname.lastname@target.se-lab.test

The planned pretext format in the lab guide is:

firstname.lastname@meridianoutfitters.com

The second format is a planned lab pretext convention, not a verified live email domain.

### 3.6 Status Page

The status page exposed seven internal hostnames:

- gitlab.target.se-lab.test
- grafana.target.se-lab.test
- mail.target.se-lab.test
- portal-admin.target.se-lab.test
- portal.target.se-lab.test
- vpn.target.se-lab.test
- wiki.target.se-lab.test

It also contained service and deployment information, HTML comments, and a Base64-encoded credential-like value.

The encoded value was decoded for documentation only. It was not used to authenticate or access any service.

**Guide discrepancy:** The task guide expected at least nine hostnames, but the actual status page exposed seven. No additional hostnames were invented.

### 3.7 Configuration Backup

The exposed config backup contained:

- Database connection information.
- A plaintext database password.
- Administrator usernames and SHA-1 password hashes.
- References to weak password strings in code comments.
- Redacted Okta credential placeholders.
- Internal notification addresses.
- Comments about password rotation and a backup containing personal information.

Secret values are intentionally not reproduced in this report.

**Risk:** Exposed configuration files can disclose credentials, database details and internal operational information.

### 3.8 Monitoring Dashboard

The dashboard JSON exposed:

- Service-account and dashboard information.
- Recent login records.
- Internal network segments.
- Alert recipient information.
- An internal publication note.

**Risk:** Monitoring data may expose internal network structure, account activity and operational details.

### 3.9 Git Repository Exposure

The exposed Git configuration and HEAD reflog revealed:

- Internal repository naming and configuration.
- Service-account identity.
- Six commit records.
- Four unique developer email addresses.
- Commit messages referencing authentication, APIs, backups and internal endpoints.

**Guide discrepancy:** The guide expected five commit records. The retrieved file contained six.

The remote GitLab repository was not accessed.

## 4. Role Archetypes and Potential Social-Engineering Risk

| Role archetype | Person | Potential risk area |
|---|---|---|
| Finance Lead | Priya Nair | Invoice and vendor-related impersonation |
| IT Administrator | Omar Reyes | IT support and account-related impersonation |
| HR Manager | Lena Fisher | Benefits and onboarding impersonation |
| Software Engineer | Kwame Osei | Development and CI-related impersonation |
| Sales | Dana Brooks | Customer and account-related impersonation |
| CFO | Marcus Webb | Executive impersonation and financial authority |

These are risk scenarios for awareness and defensive testing, not evidence that any individual is vulnerable.

## 5. MITRE ATT&CK Technique Mapping

| Reconnaissance finding | Technique reference |
|---|---|
| HTTP header and technology discovery | T1592.002 |
| Robots.txt and sitemap discovery | T1592 |
| PDF metadata discovery | T1592.003 |
| Email address discovery | T1589.002 |
| Homepage source discovery | T1592.002 |
| About-page employee information | T1591 |
| Status-page information | T1589.001 |
| Exposed configuration and credentials | T1552.001 |
| Dashboard information | T1591.002 |
| Git history and developer information | T1589.002 |

These mappings follow the technique references supplied in the lab guide.

## 6. Key Risks Identified

1. Technology and version information disclosed in HTTP headers.
2. Internal paths disclosed through robots.txt.
3. Employee information disclosed through web pages and PDF metadata.
4. Internal hostnames and service details disclosed through the status page.
5. Sensitive configuration information exposed through a backup file.
6. Monitoring information and network segments exposed through dashboard JSON.
7. Git configuration and commit history exposed through the web server.

## 7. Recommended Defensive Actions

- Remove backup and configuration files from public web directories.
- Restrict access to monitoring dashboards and internal status information.
- Remove unnecessary metadata from publicly distributed documents.
- Review exposed credentials and rotate affected secrets.
- Replace weak password hashing with an appropriate modern password-hashing method.
- Restrict access to Git metadata and deployment directories.
- Review HTTP response headers for unnecessary technology disclosure.
- Provide employee awareness training for impersonation and phishing attempts.
- Monitor for suspicious access to sensitive paths.

## 8. Scope and Limitations

- All reconnaissance was performed against the authorized local lab target at 127.0.0.1:8081.
- Discovered internal hostnames were documented but not accessed directly.
- Exposed credentials were not used to authenticate to any service.
- No remote GitLab repository or production system was accessed.
- Findings reflect the information actually returned by the lab at the time of testing.
- Guide discrepancies have been documented rather than filled with invented data.

## 9. Conclusion

The OSINT assessment identified several information-disclosure issues involving employee identities, technology details, internal hostnames, configuration data, monitoring information and Git metadata.

These findings demonstrate how publicly exposed information can increase organisational social-engineering risk. Remediation should prioritise sensitive configuration files, credentials, internal service information and access controls.

**Document classification: LAB USE ONLY**
