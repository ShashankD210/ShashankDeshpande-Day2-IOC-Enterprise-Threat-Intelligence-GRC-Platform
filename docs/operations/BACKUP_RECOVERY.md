# Backup and Recovery

## Scope
Back up configuration without embedding secrets, database (if enabled), approved audit records, reports/evidence according to retention policy, and deployment manifests.

## Requirements
- Encrypt backups in transit and at rest; separate backup credentials from runtime credentials.
- Maintain at least one logically/administratively separate copy.
- Restrict restore permissions and log restore operations.
- Define business-approved RPO/RTO; do not assume the example values below are approved.
- Test restore at least quarterly and after major platform changes.
- Validate integrity and application functionality after restore.

## Recovery exercise record
Record date, scope, restore point, elapsed time, data loss, validation performed, issues, owner and corrective actions.
