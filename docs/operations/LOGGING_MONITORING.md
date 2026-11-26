# Logging and Monitoring Standard

Log security-relevant events: application start/stop, configuration changes, provider request outcome/status, rate-limit events, input rejection counts, report generation, authentication/authorization events if introduced, admin actions, backup/restore and errors.

Each event should include UTC timestamp, application/version, environment, event type, outcome and correlation/request ID. Minimise or hash sensitive IOC values where full values are not operationally necessary. Never log API keys, auth headers, passwords or secret values.

Monitor unusual request volumes, repeated 401/403/429, provider failures, unexpected egress, privilege changes, failed logins, disk exhaustion, dependency alerts and backup failures. Set alert thresholds based on baseline and business impact.
