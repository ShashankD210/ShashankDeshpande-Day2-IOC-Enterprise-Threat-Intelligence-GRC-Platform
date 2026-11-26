# Threat Model (STRIDE)

| Threat | Example | Impact | Baseline mitigations |
|---|---|---|---|
| Spoofing | Stolen future analyst account | Unauthorised access | SSO, MFA, RBAC, session controls |
| Tampering | Modified report or SQLite file | Incorrect investigation/audit | File permissions, integrity checks, backups, signed releases |
| Repudiation | Analyst denies an action | Weak accountability | Centralised append-only audit events with time sync |
| Information disclosure | API key in Git history/logs | Provider account abuse | Secret scanning, redaction, rotation |
| Denial of service | Huge IOC file or API throttling | Resource exhaustion | Input limits, timeouts, bounded retries, queue quotas |
| Elevation of privilege | Web/API authorization flaw | Full platform compromise | Least privilege, code review, tests, hardened deployment |

## Abuse cases
- Maliciously large input file: set file-size and record-count limits before web upload.
- Malformed provider response: validate schema and fail closed.
- Malicious Markdown content: escape table delimiters and HTML where applicable.
- DNS/egress manipulation: restrict destinations and validate TLS.
- Dependency compromise: lock dependencies, review updates, scan and pin release artefacts.
- IOC data exfiltration: classify data, restrict provider submission, log outbound provider and count.

## Residual risk
Provider reputation can be stale, incomplete or incorrect. The tool must not automatically block traffic or declare compromise solely from this score. Require analyst validation and corroborating telemetry before response actions.
