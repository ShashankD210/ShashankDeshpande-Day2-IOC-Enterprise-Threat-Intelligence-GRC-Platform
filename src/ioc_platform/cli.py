"""Command-line interface for IOC enrichment."""
from __future__ import annotations

import argparse
import html
import ipaddress
import json
import sys
import time
from pathlib import Path
from typing import Any

import requests
from fpdf import FPDF

from .enrichment import EnrichmentError, OTXClient

__version__ = "0.1.0"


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


def render_markdown(rows: list[dict[str, Any]]) -> str:
    lines = ["| IP | Country | Threat Score |", "|---|---|---:|"]
    for row in rows:
        country = str(row["country"]).replace("|", r"\|").replace("\n", " ")
        lines.append(f"| {row['ip']} | {country} | {row['threat_score']} |")
    return "\n".join(lines) + "\n"


def render_html(rows: list[dict[str, Any]]) -> str:
    escaped_rows = []
    for row in rows:
        country = html.escape(str(row["country"])).replace("\n", " ")
        escaped_rows.append(
            f"<tr><td>{html.escape(row['ip'])}</td>"
            f"<td>{country}</td>"
            f"<td>{row['threat_score']}</td></tr>"
        )
    rows_html = "\n".join(escaped_rows)
    return (
        "<!DOCTYPE html>\n"
        "<html lang=\"en\">\n"
        "<head>\n"
        '  <meta charset=\"UTF-8\">\n'
        '  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">\n'
        "  <title>IOC Enrichment Report</title>\n"
        "  <style>\n"
        "    body { font-family: Arial, sans-serif; margin: 2em; }\n"
        "    h1 { color: #333; }\n"
        "    table { border-collapse: collapse; width: 100%; margin-top: 1em; }\n"
        "    th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }\n"
        "    th { background-color: #f2f2f2; }\n"
        "    tr:nth-child(even) { background-color: #f9f9f9; }\n"
        "    .disclaimer { font-style: italic; color: #666; margin-top: 1em; }\n"
        "  </style>\n"
        "</head>\n"
        "<body>\n"
        "  <h1>IOC Enrichment Report</h1>\n"
        '  <p class="disclaimer">Threat Score is a local heuristic: min(100, OTX pulse count × 10). '
        "It is not an official OTX score or a probability of compromise.</p>\n"
        "  <table>\n"
        "    <thead>\n"
        "      <tr><th>IP</th><th>Country</th><th>Threat Score</th></tr>\n"
        "    </thead>\n"
        "    <tbody>\n"
        f"{rows_html}\n"
        "    </tbody>\n"
        "  </table>\n"
        "</body>\n"
        "</html>\n"
    )


def render_json(rows: list[dict[str, Any]]) -> str:
    output = {
        "report": "IOC Enrichment Report",
        "disclaimer": "Threat Score is a local heuristic: min(100, OTX pulse count × 10). "
        "It is not an official OTX score or a probability of compromise.",
        "indicators": rows,
    }
    return json.dumps(output, indent=2) + "\n"


def render_pdf(rows: list[dict[str, Any]]) -> bytes:
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(0, 10, "IOC Enrichment Report", new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.ln(5)
    pdf.set_font("Helvetica", "I", 9)
    pdf.multi_cell(
        0,
        5,
        "Threat Score is a local heuristic: min(100, OTX pulse count x 10). "
        "It is not an official OTX score or a probability of compromise.",
    )
    pdf.ln(5)
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(40, 8, "IP", border=1)
    pdf.cell(60, 8, "Country", border=1)
    pdf.cell(30, 8, "Threat Score", border=1, new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 10)
    for row in rows:
        country = str(row["country"])
        pdf.cell(40, 8, row["ip"], border=1)
        pdf.cell(60, 8, country, border=1)
        pdf.cell(30, 8, str(row["threat_score"]), border=1, new_x="LMARGIN", new_y="NEXT")
    return bytes(pdf.output())


def detect_format(output: Path | None, explicit_format: str | None) -> str:
    if explicit_format:
        return explicit_format
    if output is not None:
        suffix = output.suffix.lower().lstrip(".")
        if suffix in ("html", "htm"):
            return "html"
        if suffix == "json":
            return "json"
        if suffix == "pdf":
            return "pdf"
    return "markdown"


def write_report(content: str | bytes, output: Path, fmt: str) -> None:
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        if fmt == "pdf" and isinstance(content, bytes):
            output.write_bytes(content)
        else:
            output.write_text(str(content), encoding="utf-8")
        print(f"[INFO] Report saved: {output}", file=sys.stderr)
    except OSError as exc:
        print(f"[ERROR] Cannot write report: {exc}", file=sys.stderr)
        raise


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Enrich public IP indicators using AlienVault OTX.")
    parser.add_argument("input", nargs="?", default="sample_iocs.txt")
    parser.add_argument("-o", "--output", help="Optional report output path")
    parser.add_argument(
        "-f",
        "--format",
        choices=["markdown", "html", "json", "pdf"],
        default=None,
        help="Output format (default: markdown, or inferred from output extension)",
    )
    parser.add_argument("--delay", type=float, default=None, help="Delay between requests in seconds")
    parser.add_argument("--offline", action="store_true", help="Generate report without contacting OTX (useful for testing or offline environments)")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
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

    output_path = Path(args.output) if args.output else None
    fmt = detect_format(output_path, args.format)

    if fmt == "markdown":
        report = (
            "# IOC Enrichment Report\n\n"
            "> Threat Score is a local heuristic: min(100, OTX pulse count × 10). "
            "It is not an official OTX score or a probability of compromise.\n\n"
            + render_markdown(rows)
        )
        print(report, end="")
        if output_path:
            write_report(report, output_path, fmt)
    elif fmt == "html":
        report = render_html(rows)
        print(report, end="")
        if output_path:
            write_report(report, output_path, fmt)
    elif fmt == "json":
        report = render_json(rows)
        print(report, end="")
        if output_path:
            write_report(report, output_path, fmt)
    elif fmt == "pdf":
        pdf_bytes = render_pdf(rows)
        if output_path:
            write_report(pdf_bytes, output_path, fmt)
        else:
            print("[ERROR] PDF format requires --output to specify a file path", file=sys.stderr)
            return 2

    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
