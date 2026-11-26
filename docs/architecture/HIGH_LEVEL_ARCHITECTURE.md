# High-Level Architecture (HLA)

## Purpose and scope
The platform ingests user-supplied IP indicators, validates and normalises them, queries configured threat-intelligence providers, and produces analyst-facing results. The initial deliverable is a local Python CLI. A web dashboard, REST API, multi-user workflow and persistent case management are future extensions and require additional design approval.

## Logical components
1. **Ingestion:** text/CSV upload; line limits, encoding checks, validation, deduplication.
2. **Validation:** Python `ipaddress`; reject malformed, private, loopback, link-local, multicast and reserved addresses for public-provider lookups.
3. **Enrichment adapters:** provider-specific clients; API key via environment/secret manager; bounded timeouts, retries and rate-limit handling.
4. **Normalisation:** common schema for IP, provider, country, observed time, confidence, raw-source reference and score method.
5. **Analysis:** transparent provider-specific scoring; preserve raw observations and provenance; no unsupported claim that heuristic equals probability.
6. **Presentation/export:** Markdown initially; CSV/JSON/PDF later with output escaping and access controls.
7. **Audit and GRC:** control evidence, risk and audit records are separate from threat-intelligence observations.
8. **Operations:** CI, logging, monitoring, backup, patching and incident response.

## Deployment views
- **Developer workstation:** local venv, sample data, environment variable secrets; no production data.
- **Analyst workstation / pilot:** packaged CLI; outbound HTTPS restricted to approved provider endpoints.
- **Enterprise target (future):** reverse proxy/WAF, identity provider, application service, managed database, secrets manager, central logging/SIEM, backup vault and monitored egress.

## Trust boundaries
- TB1: user file to application (untrusted content).
- TB2: application to external provider API (untrusted remote response).
- TB3: application to local filesystem/database (sensitive records).
- TB4: developer/CI pipeline to release artefacts.
- TB5: administrator access to runtime host and secrets.

## Key design principles
Least privilege, deny-by-default egress, data minimisation, secure defaults, separation of duties, immutable or tamper-evident audit logging, provider provenance, explicit retention, and secure failure handling.
