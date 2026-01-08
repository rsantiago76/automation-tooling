from __future__ import annotations

import os
import socket
from dataclasses import dataclass, asdict
from typing import Any, Dict

import httpx

from autotool.reliability import CheckError, breaker, retryable

@dataclass
class Result:
    id: str
    passed: bool
    findings: str
    evidence: Dict[str, Any]

@retryable
def http_check(url: str, expect: int = 200, timeout: float = 3.0) -> Result:
    def _call():
        r = httpx.get(url, timeout=timeout)
        return r.status_code
    try:
        code = breaker.call(_call)
    except pybreaker.CircuitBreakerError as e:
        raise CheckError("Circuit open: HTTP check suppressed") from e

    passed = (code == expect)
    return Result("http_check", passed, "OK" if passed else f"status {code} != {expect}", {"url": url, "status": code})

def tcp_check(host: str, port: int, timeout: float = 2.0) -> Result:
    s = socket.socket()
    s.settimeout(timeout)
    try:
        s.connect((host, port))
        return Result("tcp_check", True, "OK", {"host": host, "port": port})
    except Exception as e:
        return Result("tcp_check", False, str(e), {"host": host, "port": port})
    finally:
        s.close()

def env_check(var: str) -> Result:
    v = os.getenv(var)
    passed = v is not None and v != ""
    return Result("env_check", passed, "OK" if passed else "missing", {"var": var})
