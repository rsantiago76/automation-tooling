from __future__ import annotations

import argparse
from rich.console import Console
from rich.table import Table

from autotool.checks import http_check, tcp_check, env_check
from autotool.report import write_json

def main() -> None:
    p = argparse.ArgumentParser(prog="autotool", description="Automation tooling: validation + reliability checks")
    sub = p.add_subparsers(dest="cmd", required=True)

    h = sub.add_parser("http-check")
    h.add_argument("--url", required=True)
    h.add_argument("--expect", type=int, default=200)

    t = sub.add_parser("tcp-check")
    t.add_argument("--host", required=True)
    t.add_argument("--port", type=int, required=True)

    e = sub.add_parser("env-check")
    e.add_argument("--var", required=True)

    p.add_argument("--out", default="reports/latest.json")

    args = p.parse_args()
    results = []
    if args.cmd == "http-check":
        results.append(http_check(args.url, args.expect))
    elif args.cmd == "tcp-check":
        results.append(tcp_check(args.host, args.port))
    elif args.cmd == "env-check":
        results.append(env_check(args.var))

    out = write_json(results, args.out)

    c = Console()
    table = Table(title="Automation Tooling - Results")
    table.add_column("Check"); table.add_column("Status"); table.add_column("Findings")
    for r in results:
        table.add_row(r.id, "PASS" if r.passed else "FAIL", r.findings)
    c.print(table)
    print(f"Saved: {out}")

if __name__ == "__main__":
    main()
