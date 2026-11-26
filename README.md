# IOC Enterprise Threat Intelligence & GRC Platform

A GitHub-ready foundation for enriching IP indicators, managing security findings, maintaining audit evidence, and tracking security/GRC controls.

> **Status:** Starter implementation and governance documentation. This repository is not a certified security product and does not establish compliance by itself. Validate controls against your organisation's scope, legal advice, contracts, and risk appetite before production use.

## Capabilities
- IPv4/IPv6 IOC input validation and deduplication.
- AlienVault OTX enrichment adapter (free API key recommended).
- Transparent heuristic score based on OTX pulse count; not an official vendor score.
- Markdown, HTML, JSON and PDF report output and resilient handling of rate limits/transient failures.
- Security architecture, threat model, IT audit programme, control register, risk register, hardening baselines and operational procedures.
- GitHub Actions CI checks, dependency review guidance, secret-scanning guidance and issue templates.

## Quick start (Linux)
```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
export OTX_API_KEY="YOUR_KEY"
python -m ioc_platform.cli sample_iocs.txt --output reports/ioc-report.md --format markdown
python -m ioc_platform.cli sample_iocs.txt --output reports/ioc-report.html --format html
python -m ioc_platform.cli sample_iocs.txt --output reports/ioc-report.json --format json
python -m ioc_platform.cli sample_iocs.txt --output reports/ioc-report.pdf --format pdf
```
Get an OTX API key at https://otx.alienvault.com/. Without a key, access may be restricted.

## Repository map
- `src/ioc_platform/` — Python CLI and OTX client.
- `docs/architecture/` — HLD, LLD, security architecture and data flows.
- `docs/security/` — threat model, security requirements and incident procedures.
- `docs/audit/` — audit scope, test programme and evidence register.
- `docs/compliance/` — framework mapping and applicability notes.
- `docs/grc/` — risk register, control register and treatment plan.
- `docs/hardening/` — Linux, application, database, network and GitHub baselines.
- `docs/operations/` — deployment, backup, recovery and runbooks.
- `config/` — sample configuration and security headers.
- `templates/` — audit, risk, exception and evidence templates.
- `tests/` — unit tests.

## Important security notes
- Never commit API keys, tokens, production data, customer IOCs, or evidence containing secrets.
- Use a dedicated service account and least-privilege filesystem permissions.
- Treat external reputation as intelligence, not proof of compromise.
- Review provider terms, privacy implications, retention, rate limits and permitted use before sending indicators to third parties.
- The initial CLI stores no API credentials and does not persist IOC history by default.
- SQLite is suitable for a local/small deployment. Use a managed database and formal key management for multi-user production deployments.
