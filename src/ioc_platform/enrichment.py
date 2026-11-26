"""AlienVault OTX enrichment client."""
from __future__ import annotations

import ipaddress
import os
import time
from dataclasses import dataclass
from typing import Any

import requests


class EnrichmentError(Exception):
    """A recoverable IOC enrichment failure."""


@dataclass
class OTXClient:
    api_key: str | None = None
    base_url: str = "https://otx.alienvault.com/api/v1"
    timeout: int = 15
    max_retries: int = 3
    delay: float = 1.0

    @classmethod
    def from_env(cls) -> OTXClient:
        return cls(
            api_key=os.getenv("OTX_API_KEY") or None,
            base_url=os.getenv("OTX_BASE_URL", "https://otx.alienvault.com/api/v1"),
            timeout=int(os.getenv("REQUEST_TIMEOUT", "15")),
            max_retries=int(os.getenv("MAX_RETRIES", "3")),
            delay=float(os.getenv("REQUEST_DELAY_SECONDS", "1")),
        )

    def enrich(self, ip_text: str, session: requests.Session | None = None) -> dict[str, Any]:
        ip = ipaddress.ip_address(ip_text)
        if not ip.is_global:
            raise EnrichmentError("Only globally routable IP addresses are queried")
        own_session = session is None
        session = session or requests.Session()
        headers = {"Accept": "application/json"}
        if self.api_key:
            headers["X-OTX-API-KEY"] = self.api_key
        url = f"{self.base_url.rstrip('/')}/indicators/IPv{ip.version}/{ip}/general"
        try:
            payload = self._get_json(session, url, headers)
        finally:
            if own_session:
                session.close()

        country = payload.get("country_name") or payload.get("country") or "Unknown"
        pulse_count = (payload.get("pulse_info") or {}).get("count", 0)
        try:
            pulse_count = max(0, int(pulse_count))
        except (TypeError, ValueError):
            pulse_count = 0
        # Explicitly heuristic: OTX does not provide a universal numeric threat score here.
        score = min(100, pulse_count * 10)
        return {
            "ip": str(ip),
            "country": str(country),
            "threat_score": score,
            "pulse_count": pulse_count,
            "score_method": "heuristic: min(100, OTX pulse count * 10)",
            "source": "AlienVault OTX",
        }

    def _get_json(self, session: requests.Session, url: str, headers: dict[str, str]) -> dict:
        for attempt in range(max(1, self.max_retries)):
            try:
                response = session.get(url, headers=headers, timeout=self.timeout)
                if (response.status_code == 429 or response.status_code in (500, 502, 503, 504)) and attempt < self.max_retries - 1:
                        retry_after = response.headers.get("Retry-After")
                        try:
                            wait = min(float(retry_after), 60) if retry_after else 2 ** attempt
                        except ValueError:
                            wait = 2 ** attempt
                        time.sleep(max(0, wait))
                        continue
                if response.status_code in (401, 403):
                    raise EnrichmentError("OTX authentication/authorization failed; verify API key")
                response.raise_for_status()
                data = response.json()
                if not isinstance(data, dict):
                    raise EnrichmentError("Unexpected OTX response format")
                return data
            except (requests.Timeout, requests.ConnectionError) as exc:
                if attempt >= self.max_retries - 1:
                    raise EnrichmentError(f"Network request failed after retries: {exc}") from exc
                time.sleep(2 ** attempt)
            except requests.HTTPError as exc:
                raise EnrichmentError(f"OTX HTTP error: {exc}") from exc
            except ValueError as exc:
                raise EnrichmentError("OTX returned invalid JSON") from exc
        raise EnrichmentError("OTX request failed after retries")
