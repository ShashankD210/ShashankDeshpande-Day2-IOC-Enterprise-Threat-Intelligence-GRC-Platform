# GitHub Repository Security Baseline

- Set repository visibility deliberately; default private for internal development.
- Protect default branch: pull requests, required reviews, status checks, no force-push/deletion.
- Require CODEOWNERS review for security-sensitive files.
- Enable secret scanning and push protection where available; enable Dependabot alerts/security updates.
- Restrict Actions permissions to read-only by default; pin third-party Actions to reviewed immutable commit SHAs for hardened production workflows.
- Use environment protection rules and approvals for releases/deployments.
- Do not put production secrets in repository variables unless necessary; use environment secrets and short-lived credentials/OIDC where supported.
- Review dependency changes and generated artefacts.
- Tag releases and retain provenance/SBOM for production releases.
