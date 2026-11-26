# Security Requirements

| ID | Requirement | Priority | Verification |
|---|---|---|---|
| SEC-01 | No secrets committed to Git | Critical | Secret scan and repository review |
| SEC-02 | TLS certificate verification remains enabled | Critical | Code/config review |
| SEC-03 | Provider calls have finite timeouts | High | Unit test |
| SEC-04 | Retries are bounded and honour rate-limit guidance | High | Mocked API tests |
| SEC-05 | Only global IPs sent to public providers | High | Unit test |
| SEC-06 | Logs do not contain API keys | Critical | Log inspection |
| SEC-07 | Dependencies are reviewed and updated | High | CI/dependency review |
| SEC-08 | Runtime uses non-root account | High | Host audit |
| SEC-09 | Reports and evidence have restrictive permissions | High | File permission test |
| SEC-10 | Backups are encrypted and restore-tested | High | Recovery exercise |
| SEC-11 | Multi-user future release uses MFA/RBAC | Critical | Access-control test |
| SEC-12 | Retention/deletion rules are documented | High | Data governance review |
