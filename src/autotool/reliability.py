from __future__ import annotations

import pybreaker
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type

class CheckError(RuntimeError): ...

breaker = pybreaker.CircuitBreaker(fail_max=5, reset_timeout=30)

def retryable(func):
    return retry(
        reraise=True,
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=0.5, min=0.5, max=5),
        retry=retry_if_exception_type(CheckError),
    )(func)
