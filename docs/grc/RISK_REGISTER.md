# Initial GRC Risk Register

Scores below are illustrative starting points only. Re-score using the organisation's approved likelihood/impact matrix.

| Risk ID | Risk | Inherent likelihood | Impact | Initial rating | Treatment / key controls | Owner | Status |
|---|---|---:|---:|---|---|---|---|
| R-01 | API key exposed in repository or logs | 3 | 5 | High | Secret manager, scanning, rotation, redaction | Platform owner | Open |
| R-02 | Sensitive IOCs disclosed to third-party provider | 3 | 5 | High | Data classification, approval, minimisation, provider review | Data owner | Open |
| R-03 | False positive/negative reputation score drives wrong action | 4 | 4 | High | Provenance, confidence, analyst validation, no auto-block | SOC lead | Open |
| R-04 | Dependency vulnerability compromises application | 3 | 4 | High | Dependency review, scanning, patch SLAs | Engineering | Open |
| R-05 | Host compromise due to weak hardening | 3 | 5 | High | CIS-aligned baseline, patching, EDR, least privilege | IT operations | Open |
| R-06 | Evidence/log tampering undermines auditability | 2 | 4 | Medium | Central append-only logs, restricted access, time sync | Security | Open |
| R-07 | Provider rate limit/outage interrupts enrichment | 4 | 2 | Medium | Backoff, queueing, alternate provider, manual workflow | Product owner | Open |
| R-08 | Backup unavailable or cannot be restored | 2 | 5 | High | Encrypted backups, restore tests, offsite copy | IT operations | Open |

## Risk treatment options
Avoid, mitigate, transfer/share, or accept. Acceptance requires named risk owner, rationale, residual rating, expiry/review date and approval at the correct authority level.
