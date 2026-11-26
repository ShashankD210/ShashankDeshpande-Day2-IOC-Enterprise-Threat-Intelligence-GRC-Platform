# Application, Database and Network Hardening

## Python/application
- Use supported Python; isolate dependencies in a virtual environment.
- Install from reviewed requirements; use a lock file with hashes for controlled production builds.
- Run as non-root; make code directories read-only at runtime.
- Validate file size, encoding, row count and address format.
- Use finite HTTP timeouts, bounded retries, provider allowlists and TLS verification.
- Redact secrets and sensitive payloads from logs.
- Keep error output useful but avoid stack traces or internal details in user-facing interfaces.
- Escape exported content; protect against spreadsheet formula injection in future CSV exports.

## SQLite (if persistence is added)
- Keep DB outside web root and restrict file/directory permissions.
- Use parameterised SQL, schema migrations and transactions.
- Define retention and deletion; encrypt volume/backups where required.
- Avoid concurrent multi-user write workloads beyond SQLite's design; migrate to managed PostgreSQL for scale.
- Do not store API keys or passwords in the database.

## Network
- Egress allowlist only to required provider APIs, DNS, NTP, identity and logging endpoints.
- Permit outbound HTTPS only where operationally justified; validate certificates.
- Do not expose SQLite files or database ports over the network.
- Place future web service behind TLS reverse proxy/WAF; rate-limit and authenticate API endpoints.
- Segment admin access from analyst/user traffic.
