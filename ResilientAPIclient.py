#Three things make a client resilient: timeouts on every call, retries with exponential backoff and jitter for transient failures only (network errors, 429 and 5xx), and failing fast on client errors like 400 or 404. I reuse a Session for connection pooling and honor Retry-After when the server sends it.

import time
import random
import requests

class ResilientClient:
    RETRY_STATUS = {429, 500, 502, 503, 504}

    def __init__(self, base_url, retries=5, timeout=5.0, base_delay=0.5, cap=10.0):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()     # connection pooling
        self.retries = retries
        self.timeout = timeout
        self.base_delay = base_delay
        self.cap = cap

    def get(self, path, **kwargs):
        url = f"{self.base_url}/{path.lstrip('/')}"
        for attempt in range(self.retries):
            try:
                resp = self.session.get(url, timeout=self.timeout, **kwargs)
                if resp.status_code not in self.RETRY_STATUS:
                    resp.raise_for_status()    # 4xx raises immediately, no retry
                    return resp.json()
                delay = self._retry_after(resp, attempt)
            except (requests.ConnectionError, requests.Timeout):
                delay = self._backoff(attempt)
            if attempt == self.retries - 1:
                raise RuntimeError(f"GET {url} failed after {self.retries} attempts")
            time.sleep(delay)

    def _backoff(self, attempt):
        d = min(self.cap, self.base_delay * 2 ** attempt)
        return d * random.uniform(0.5, 1.5)    # jitter

    def _retry_after(self, resp, attempt):
        header = resp.headers.get("Retry-After")
        if header and header.isdigit():
            return min(self.cap, int(header))
        return self._backoff(attempt)