# Linux Server Hardening Baseline

Apply only after testing against the target distribution and business requirements. Commands below are examples; adapt for Ubuntu/Debian or RHEL-family systems.

## Baseline
- Use a currently supported, minimal server image; remove unused packages/services.
- Apply security updates on a defined schedule and emergency patch process.
- Run the application as a dedicated non-login service account, never root.
- Restrict SSH: key-based auth, disable direct root login, limit source networks, MFA/bastion where available.
- Enable host firewall; default deny inbound; permit only documented management/application ports.
- Enforce least-privilege ownership and permissions for app, reports, logs and secrets.
- Enable time synchronisation; forward security logs to central monitoring.
- Enable endpoint detection/anti-malware where appropriate.
- Use disk encryption for portable or sensitive systems; encrypt backups.
- Monitor disk, CPU, memory, process, authentication and network events.

## Example checks (read-only)
```bash
cat /etc/os-release
uname -r
systemctl --type=service --state=running
ss -tulpn
sudo ufw status verbose        # Ubuntu where UFW is used
sudo firewall-cmd --list-all   # RHEL where firewalld is used
sudo systemctl status ssh
sudo find /opt/ioc-platform -maxdepth 2 -type f -perm /o+w -ls
```

## Change safety
Do not blindly apply generic hardening scripts on production. Validate console access, backup, application dependencies and rollback before changing SSH, firewall, kernel or cryptographic settings.
