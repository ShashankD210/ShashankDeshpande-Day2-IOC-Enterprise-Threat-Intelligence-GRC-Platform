# Security Architecture

## Security objectives
Confidentiality of credentials and submitted indicators; integrity and traceability of enrichment/audit records; availability through bounded resource use and graceful provider failures; accountability for privileged actions.

## Security zones
- User zone: analyst workstation/browser.
- Application zone: CLI now; API/dashboard only after separate review.
- Data zone: local report files now; database in future.
- External zone: OTX and any later intelligence providers.
- Build zone: GitHub repository and CI runners.
- Operations zone: host administration, backup and central monitoring.

## Controls by layer
| Layer | Required controls |
|---|---|
| Identity | Individual accounts for future web mode, MFA, RBAC, session expiry, no shared admin |
| Application | Input validation, output encoding, dependency pinning, safe error messages, secure defaults |
| API integration | HTTPS certificate validation, timeouts, retries, rate limiting, secret redaction, provider allowlist |
| Data | Minimise stored IOCs, encryption at rest where sensitive, restrictive permissions, retention and deletion |
| Host | Supported OS, patching, non-root execution, host firewall, SSH hardening, EDR/anti-malware where required |
| Network | Egress allowlist, DNS controls, TLS, segmentation, no public database listener |
| Build/release | Protected branches, review, CI tests, dependency and secret scans, signed/tagged releases |
| Logging | UTC timestamps, actor/action/result, correlation ID; no secrets or unnecessary raw IOC disclosure |
| Resilience | Encrypted backups, restore tests, documented RPO/RTO, incident runbooks |

## Authentication and authorization
The CLI relies on operating-system user controls. A future multi-user application must integrate enterprise SSO/OIDC, MFA, role-based access, least privilege and periodic access recertification. Suggested roles: Viewer, Analyst, Auditor, GRC Manager, Security Administrator and Platform Administrator. Avoid granting platform administration to ordinary analysts.

## Secrets
Use environment variables only for local development. Production must use a secrets manager or protected deployment secret store, rotation, access logging and separate credentials per environment. Never put keys in source, screenshots, logs, issue trackers or client-side code.

## Data handling
Treat submitted IOCs and enrichment results as potentially sensitive operational data. Establish lawful purpose, provider-sharing approval, classification, retention and deletion rules. Avoid uploading internal/private addresses to public services. Use synthetic data for demos and tests.

## Threat model
See `../security/THREAT_MODEL.md`. Review on material architecture changes and at least annually.
