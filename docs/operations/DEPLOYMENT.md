# Deployment Guide

## Local development
1. Clone repository.
2. Create and activate virtual environment.
3. Install `requirements-dev.txt`.
4. Copy `.env.example` to `.env` and set OTX_API_KEY in shell/environment (do not commit `.env`).
5. Run tests: `pytest -q`.
6. Run: `python -m ioc_platform.cli sample_iocs.txt --output reports/report.md`.

## Pilot deployment
- Use a dedicated supported Linux VM, non-root service account and restricted egress.
- Store secrets in approved secret store.
- Define data classification, provider-sharing approval, retention, monitoring and support owner.
- Restrict access to generated reports.
- Perform vulnerability assessment and security review before onboarding operational data.

## Production readiness gates
Architecture approval; threat model review; privacy/legal review; penetration test for web/API components; backup/restore test; monitoring and incident runbook; change/release approval; risk acceptance; operational ownership and support.
