"""Client for the National Weather Service alerts API."""

import logging
import os
import time

import requests
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)
USER_AGENT_EMAIL = os.getenv("USER_AGENT_EMAIL", "you@example.com")
USER_AGENT = f"weather-calling ({USER_AGENT_EMAIL})"


def fetch_alerts_for_point(lat: float, lon: float) -> list[dict]:
    """Fetch active alerts for a lat/lon point."""
    url = f"https://api.weather.gov/alerts/active?point={lat},{lon}"
    headers = {"User-Agent": USER_AGENT}

    for attempt in range(3):
        try:
            response = requests.get(url, headers=headers, timeout=10)
            if response.ok:
                data = response.json()
                return data.get("features", [])
            logger.warning("NWS API non-200: %s", response.status_code)
        except requests.RequestException as exc:
            logger.warning("NWS API error: %s", exc)

        time.sleep(2**attempt)

    return []


def normalize_alert(feature: dict) -> dict:
    """Normalize a raw NWS feature into a simpler dict."""
    properties = feature.get("properties", {}) if isinstance(feature, dict) else {}
    return {
        "id": feature.get("id") if isinstance(feature, dict) else None,
        "event": properties.get("event"),
        "severity": properties.get("severity"),
        "headline": properties.get("headline"),
        "effective": properties.get("effective"),
        "geometry": feature.get("geometry") if isinstance(feature, dict) else None,
    }
