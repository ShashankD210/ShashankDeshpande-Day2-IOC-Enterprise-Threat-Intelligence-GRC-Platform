"""Command-line interface for IOC enrichment."""
from __future__ import annotations

import argparse
import ipaddress
import sys
import time
from pathlib import Path

import requests

from .enrichment import EnrichmentError, OTXClient


def load_iocs(path: Path) -> list[str]:
    seen: set[str] = set()
    values: list[str] = []
    with path.open(encoding="utf-8") as handle:
        for line_no, line in enumerate(handle, 1):
            value = line.split("#", 1)[0].strip()
            if not value:
                continue
            try:
                parsed = ipaddress.ip_address(value)
            except ValueError:
                print(f"[WARN] line {line_no}: invalid IP skipped", file=sys.stderr)
                continue
            if not parsed.is_global:
                print(f"[WARN] line {line_no}: non-public IP skipped: {parsed}", file=sys.stderr)
                continue
            normalized = str(parsed)
            if normalized not in seen:
                seen.add(normalized)
                values.append(normalized)
    return values


def render_markdown(rows: list[dict]) -> str:
    lines = ["| IP | Country | Threat Score |", "|---|---|---:|"]
    for row in rows:
        country = str(row["country"]).replace("|", r"\|").replace("\n", " ")
        lines.append(f"| {row['ip']} | {country} | {row['threat_score']} |")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Enrich public IP indicators using AlienVault OTX.")
    parser.add_argument("input", nargs="?", default="sample_iocs.txt")
    parser.add_argument("-o", "--output", help="Optional Markdown report path")
    parser.add_argument("--delay", type=float, default=None, help="Delay between requests in seconds")
    parser.add_argument("--offline", action="store_true", help="Generate report without contacting OTX (useful for testing or offline environments)")
    args = parser.parse_args(argv)
    if args.delay is not None and args.delay < 0:
        parser.error("--delay must be >= 0")
    if args.offline:
        client = None
        delay = 0
        session = None
    else:
        client = OTXClient.from_env()
        delay = args.delay if args.delay is not None else 0
        session = requests.Session()
    try:
        iocs = load_iocs(Path(args.input))
    except OSError as exc:
        print(f"[ERROR] Cannot read input: {exc}", file=sys.stderr)
        return 2
    if not iocs:
        print("[WARN] No valid public IPs found.", file=sys.stderr)
        return 1

    rows, failures = [], 0
    for index, ip in enumerate(iocs):
        if args.offline:
            # Offline mode: create placeholder row without network call
            row = {"ip": ip, "country": "Offline", "threat_score": "N/A"}
            print(f"[OFFLINE] {ip}: placeholder used", file=sys.stderr)
        else:
            assert client is not None  # nosec B101
            try:
                row = client.enrich(ip, session=session)
                print(f"[OK] {ip}: {row['country']} score={row['threat_score']}", file=sys.stderr)
            except (EnrichmentError, ValueError) as exc:
                failures += 1
                print(f"[ERROR] {ip}: {exc}", file=sys.stderr)
                row = {"ip": ip, "country": "Lookup failed", "threat_score": "N/A"}
        rows.append(row)
        if index < len(iocs) - 1 and delay:
            time.sleep(delay)

    report = (
        "# IOC Enrichment Report\n\n"
        "> Threat Score is a local heuristic: min(100, OTX pulse count × 10). "
        "It is not an official OTX score or a probability of compromise.\n\n"
        + render_markdown(rows)
    )
    print(report, end="")
    if args.output:
        try:
            output = Path(args.output)
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(report, encoding="utf-8")
            print(f"[INFO] Report saved: {output}", file=sys.stderr)
        except OSError as exc:
            print(f"[ERROR] Cannot write report: {exc}", file=sys.stderr)
            return 2
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
