# Security Incident Response Runbook

## Preparation
Maintain named incident commander, security contact, provider contacts, asset inventory, backups, and access to central logs. Test the contact tree.

## Triage
1. Record time (UTC), reporter, affected asset, indicator, observed impact and evidence location.
2. Classify severity using business impact, scope, data sensitivity and active exploitation.
3. Preserve logs and artefacts; do not alter original evidence.
4. Avoid submitting confidential IOCs to public providers until sharing is approved.

## Containment
Disable compromised credentials, isolate affected host/network segment where appropriate, block malicious egress using approved change process, and preserve forensic evidence.

## Eradication and recovery
Remove persistence, patch root cause, rotate secrets, restore from known-good backups, validate monitoring and perform heightened observation.

## Communications
Follow legal, regulatory, contractual and internal notification timelines. The platform does not determine statutory notification obligations; consult privacy/legal teams.

## Lessons learned
Document root cause, timeline, impact, control failures, corrective actions, owners and due dates. Track actions in the GRC register.
