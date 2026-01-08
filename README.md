# automation-tooling

A small, reusable **Python library + CLI** for deployment validation, infrastructure checks, and reliability utilities.

## What this signals
- Python packaging, CLI ergonomics
- Repeatable validation checks (HTTP, DNS, env, ports)
- Reliability patterns (retry decorator, circuit breaker wrapper)

## Install (dev)
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
```

## CLI examples
```bash
autotool http-check --url https://example.com --expect 200
autotool tcp-check --host localhost --port 5432
autotool env-check --var DATABASE_URL
```

## Diagram
```mermaid
flowchart LR
  CLI[autotool CLI] --> Checks[Validation checks]
  Checks --> Report[JSON report]
```
