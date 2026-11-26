# IT Audit Programme

## Objective
Assess design and operating effectiveness of controls for IOC ingestion, external enrichment, credential management, application security, host/network security, logging, backup and governance.

## Scope
Include source repository, CI/CD, developer and analyst endpoints, deployment host, secrets, provider integrations, reports, database if enabled, and operational processes. Exclude provider internal controls unless supported by independent assurance reports.

## Audit approach
1. Confirm system owner, purpose, data classification, users, environments and architecture.
2. Obtain approved policies, asset inventory, data-flow diagram, risk assessment and change history.
3. Select samples across users, changes, API calls, alerts, backups and access reviews.
4. Test control design and operating effectiveness; retain evidence with date, source, owner and integrity metadata.
5. Rate findings by impact/likelihood and agree remediation owner/date.
6. Issue report and track closure with retesting.

## Control test plan
| Domain | Audit test | Evidence examples |
|---|---|---|
| Governance | Approved owner, scope, risk acceptance | Charter, RACI, signed approvals |
| Asset management | Inventory and ownership current | Asset register, discovery export |
| Access | Least privilege, MFA, access recertification | IdP settings, access review |
| Secrets | No secrets in Git/logs; rotation | Secret scan, vault audit |
| Secure SDLC | Peer review and CI gates | PRs, workflow runs, scan output |
| Input validation | Invalid/private IP rejected | Test output, code review |
| API security | TLS, timeouts, rate-limit handling | Config, test evidence |
| Host hardening | Supported OS, patching, firewall, SSH | Baseline and command outputs |
| Logging | Relevant events, UTC, access restrictions | Sample logs, SIEM rules |
| Backup/DR | Encrypted backups and restore test | Backup config, restore record |
| Vulnerability management | Scan, prioritise, remediate | Scan reports, tickets |
| Privacy | Purpose, minimisation, retention, sharing | Data inventory, DPIA where required |
| Change management | Approved, tested, traceable releases | Change tickets, tags |
| Supplier risk | Provider terms and risk review | Vendor assessment, terms |

## Finding severity
- Critical: likely material compromise, uncontrolled sensitive data exposure or critical control failure.
- High: significant security exposure requiring urgent remediation.
- Medium: meaningful weakness with bounded impact.
- Low: limited exposure or process improvement.
- Observation: enhancement opportunity without a confirmed control failure.

Use organisation-approved rating criteria and document rationale. Do not equate a failed checklist item automatically with a regulatory breach.
