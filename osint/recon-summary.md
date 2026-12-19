
# Day 3 – OSINT Reconnaissance Summary

**Target:** Meridian Outfitters (fictional authorized lab)  
**Analyst:** Asha  
**Date:** 12 December 2026  
**Classification:** LAB USE ONLY  
**Target URL:** http://127.0.0.1:8081

## 1. Executive Summary

An OSINT reconnaissance exercise was conducted against the authorized local Meridian Outfitters lab environment. The assessment examined HTTP headers, website structure, public-facing pages, PDF metadata, exposed configuration files, monitoring information, and Git repository artifacts.

The exercise identified employee information, technology details, internal hostnames, development metadata, and sensitive information exposed through backup and monitoring files.

All investigation was restricted to the local lab target.

## 2. Website and Server Findings

HTTP response: 200 OK

Identified response information:
- Web server: nginx (version suppressed)
- Application: Meridian-Portal/2.3.1
- PHP version disclosed: 7.4.29
- Backend references: Okta SSO, Microsoft 365, PostgreSQL 14
- Build pipeline: gitlab-runner #4287
- Content author: svc-ci@gitlab.target.se-lab.test

The robots.txt file disclosed six restricted paths. The sitemap contained ten URLs.

## 3. Employee and Email Findings

The local team page and automated Python script identified five current employee records:

| Name | Role |
|---|---|
| Priya Nair | Finance Lead |
| Omar Reyes | IT Administrator |
| Lena Fisher | HR Manager |
| Kwame Osei | Software Engineer |
| Dana Brooks | Sales |

Email naming convention observed:

`first.last@target.se-lab.test`

Omar Reyes's obfuscated email address was successfully normalized.

Rohan Vance was excluded because the page identified him as a former employee whose address is no longer monitored.

## 4. PDF Metadata Findings

Three PDF documents were examined using ExifTool.

Metadata disclosed:
- Lena Fisher as an author of the Finance Analyst job description.
- Nadia Harper as an author of the SRE job description and quarterly report.
- Maria Silva (msilva) as a last-modified identity in the SRE job description.
- nharper-adm and the CI build service appeared in quarterly report metadata.

These are metadata-derived identities and should not automatically be treated as confirmed active employees.

## 5. Organizational and Technology Findings

The About page identified Marcus Webb as CFO, responsible for finance and procurement.

Vendor relationships included:
- Cascade Freight Solutions
- Alpine Textile Co-op
- Kestrel Payments

The page also referenced Microsoft 365, Okta SSO, Confluence, and GitLab CE.

## 6. Internal Hostname Findings

The status page disclosed seven hostnames:

- vpn.target.se-lab.test
- gitlab.target.se-lab.test
- portal.target.se-lab.test
- mail.target.se-lab.test
- wiki.target.se-lab.test
- grafana.target.se-lab.test
- portal-admin.target.se-lab.test

The implementation guide expected nine hostnames, but only seven were present in the inspected page. No additional hostnames were invented or assumed.

## 7. Sensitive Exposure Findings

The configuration backup disclosed:
- Internal database host and port.
- Database account information and a plaintext password.
- Administrator account records containing SHA-1 password hashes.
- Comments referencing weak password values.
- Password rotation and backup-cleanup TODO notes.

The status page source contained a Base64-encoded credential-like value. It was decoded for documentation only and was not used to authenticate.

The dashboard JSON disclosed internal network segments, recent login records, and alert recipient information.

## 8. Git Repository Findings

The Git configuration disclosed:
- Remote repository: git@gitlab.target.se-lab.test:web/meridian-portal.git
- Git author identity: svc-ci
- Branch: main

The inspected Git history contained six commit records, compared with the five expected in the task checklist.

Commit messages referenced authentication, employee APIs, backup paths, a debug endpoint, and CI deployment.

No remote repository was accessed.

## 9. Automation and Validation

The Python reconnaissance script:
- Retrieved the local team page.
- Extracted five current employee records.
- Normalized an obfuscated email.
- Excluded one former employee.
- Saved structured results to targets.json.

The JSON output was validated using Python's JSON tool.

TheHarvester public-source collection was not performed against an external domain because the exercise remained restricted to the local lab environment.

## 10. Security Recommendations

1. Remove sensitive backup files from public web directories.
2. Rotate exposed credentials and review affected accounts.
3. Replace SHA-1 password storage with a modern password-hashing algorithm.
4. Restrict access to monitoring dashboards and internal information.
5. Remove unnecessary server and application details from HTTP headers.
6. Review source-code comments and deployment artifacts before publication.
7. Remove sensitive personal information from backups.
8. Apply access controls to internal services and administrative paths.

## 11. Conclusion

The Day 3 reconnaissance exercise demonstrated how publicly accessible website resources, document metadata, configuration backups, monitoring artifacts, and Git information can reveal organizational and technical details.

The findings are limited to the fictional Meridian Outfitters lab and were collected through the authorized local target only.

**End of Report – LAB USE ONLY**
