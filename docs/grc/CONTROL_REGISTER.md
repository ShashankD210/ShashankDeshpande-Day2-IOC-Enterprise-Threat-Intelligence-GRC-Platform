# Security Control Register

| Control ID | Control objective | Minimum requirement | Owner | Frequency | Evidence | Status |
|---|---|---|---|---|---|---|
| GOV-01 | Accountability | Named system and data owners | Business owner | Annual/change | RACI, approvals | TBD |
| IAM-01 | Access governance | Unique accounts, least privilege, MFA for remote/admin access | IT/IAM | Quarterly | Access review | TBD |
| SEC-01 | Secret protection | No secrets in source; managed storage and rotation | Engineering | Continuous | Scan/vault logs | TBD |
| APP-01 | Input validation | Reject malformed/non-global IPs for public lookups | Engineering | Each release | Tests | Implemented in CLI |
| APP-02 | Resilience | Timeouts, bounded retries and safe errors | Engineering | Each release | Tests | Implemented in CLI |
| NET-01 | Egress control | Allow only required destinations/ports | Network | Quarterly | Firewall rules | TBD |
| OS-01 | Host hardening | Supported OS, baseline, non-root service | IT operations | Monthly | Compliance scan | TBD |
| LOG-01 | Audit logging | UTC, access restricted, retention defined | Security | Monthly | SIEM/log review | TBD |
| VUL-01 | Vulnerability management | Scan and remediate by severity SLA | Security/IT | Monthly | Scan/tickets | TBD |
| BCP-01 | Recovery | Encrypted backups and restore testing | IT operations | Quarterly | Restore report | TBD |
| PRIV-01 | Data governance | Purpose, sharing, retention and deletion approved | Privacy/data owner | Annual/change | Data inventory | TBD |
| CHG-01 | Change control | Peer review, testing and approved release | Engineering | Each release | PR/release record | TBD |
