# IOC Enterprise Threat Intelligence & GRC Platform

A GitHub-ready foundation for enriching IP indicators, managing security findings, maintaining audit evidence, and tracking security/GRC controls.

> **Status:** Starter implementation and governance documentation. This repository is not a certified security product and does not establish compliance by itself. Validate controls against your organisation's scope, legal advice, contracts, and risk appetite before production use.

## Capabilities

- IPv4/IPv6 IOC input validation and deduplication.
- AlienVault OTX enrichment adapter (free API key recommended).
- Transparent heuristic score based on OTX pulse count; not an official vendor score.
- Markdown, HTML, JSON and PDF report output with resilient handling of rate limits/transient failures.
- Offline mode for testing without network access.
- Configurable request delay, timeout, retries and base URL via environment variables.
- Security architecture, threat model, IT audit programme, control register, risk register, hardening baselines and operational procedures.
- GitHub Actions CI checks, dependency review guidance, secret-scanning guidance and issue templates.

## Quick start (Linux)

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
export OTX_API_KEY="YOUR_KEY"
```

Generate reports in any supported format:

```bash
# Markdown (default)
python -m ioc_platform.cli sample_iocs.txt --output reports/ioc-report.md --format markdown

# HTML
python -m ioc_platform.cli sample_iocs.txt --output reports/ioc-report.html --format html

# JSON
python -m ioc_platform.cli sample_iocs.txt --output reports/ioc-report.json --format json

# PDF (requires --output)
python -m ioc_platform.cli sample_iocs.txt --output reports/ioc-report.pdf --format pdf
```

The `--format` flag is optional; if omitted, the format is auto-detected from the output file extension (`.md`, `.html`, `.json`, `.pdf`). PDF output always requires `--output` because it is a binary format.

Run offline (no OTX API call):

```bash
python -m ioc_platform.cli sample_iocs.txt --offline --output reports/ioc-report.md
```

Add a delay between requests (useful for rate-limit avoidance):

```bash
python -m ioc_platform.cli sample_iocs.txt --delay 1.0 --output reports/ioc-report.md
```

Get an OTX API key at https://otx.alienvault.com/. Without a key, access may be restricted.

## CLI reference

```
usage: cli [-h] [-o OUTPUT] [-f {markdown,html,json,pdf}] [--delay DELAY]
           [--offline] [input]

positional arguments:
  input                 Input file with IOCs (default: sample_iocs.txt)

optional arguments:
  -h, --help            show this help message and exit
  -o OUTPUT, --output OUTPUT
                        Optional report output path
  -f {markdown,html,json,pdf}, --format {markdown,html,json,pdf}
                        Output format (default: markdown, or inferred from
                        output extension)
  --delay DELAY         Delay between requests in seconds
  --offline             Generate report without contacting OTX (useful for
                        testing or offline environments)
```

Exit codes: `0` success, `1` no valid IPs or enrichment failures, `2` I/O error.

## Environment variables

| Variable | Default | Description |
|---|---|---|
| `OTX_API_KEY` | (none) | AlienVault OTX API key |
| `OTX_BASE_URL` | `https://otx.alienvault.com/api/v1` | OTX API base URL |
| `REQUEST_TIMEOUT` | `15` | HTTP request timeout in seconds |
| `MAX_RETRIES` | `3` | Maximum retry attempts for transient failures |
| `REQUEST_DELAY_SECONDS` | `1` | Delay between requests in seconds |

Copy `.env.example` to `.env` for local use; never commit real credentials.

## Repository map

- `src/ioc_platform/` — Python CLI and OTX client.
- `docs/architecture/` — HLD, LLD, security architecture and data flows.
- `docs/security/` — threat model, security requirements and incident procedures.
- `docs/audit/` — audit scope, test programme and evidence register.
- `docs/compliance/` — framework mapping and applicability notes.
- `docs/grc/` — risk register, control register and treatment plan.
- `docs/hardening/` — Linux, application, database, network and GitHub baselines.
- `docs/operations/` — deployment, backup, recovery and runbooks.
- `templates/` — audit, risk, exception and evidence templates.
- `tests/` — unit tests.

## Important security notes

- Never commit API keys, tokens, production data, customer IOCs, or evidence containing secrets.
- Use a dedicated service account and least-privilege filesystem permissions.
- Treat external reputation as intelligence, not proof of compromise.
- Review provider terms, privacy implications, retention, rate limits and permitted use before sending indicators to third parties.
- The initial CLI stores no API credentials and does not persist IOC history by default.
- SQLite is suitable for a local/small deployment. Use a managed database and formal key management for multi-user production deployments.

## Running tests

```bash
pytest -q
```

## Linting and type checking

```bash
ruff check src tests
bandit -q -r src
mypy src
```
