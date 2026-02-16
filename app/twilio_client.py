"""Twilio client helpers."""

import html
import logging
import os
from urllib.parse import quote

from dotenv import load_dotenv
from twilio.rest import Client

load_dotenv()

logger = logging.getLogger(__name__)


def place_call(to_number: str, twiml_url: str | None = None, twiml: str | None = None) -> str:
    """Place an outbound call and return the call SID."""
    account_sid = os.getenv("TWILIO_ACCOUNT_SID")
    auth_token = os.getenv("TWILIO_AUTH_TOKEN")
    from_number = os.getenv("TWILIO_FROM_NUMBER")

    if not account_sid or not auth_token or not from_number:
        raise ValueError("Missing Twilio configuration in environment")

    if not twiml_url and not twiml:
        raise ValueError("Provide either twiml_url or twiml")

    client = Client(account_sid, auth_token)
    call = client.calls.create(from_=from_number, to=to_number, url=twiml_url, twiml=twiml)
    logger.info("Placed call %s to %s", call.sid, to_number)
    return call.sid


def text_to_twiml_url(text: str) -> str:
    """Build a TwiML URL for the alert text."""
    base_url = os.getenv("TWIML_BASE_URL", "http://localhost:8000")
    return f"{base_url}/twiml/alert/adhoc?text={quote(text)}"


def text_to_twiml(text: str) -> str:
    """Build inline TwiML from the alert text."""
    escaped = html.escape(text)
    return (
        "<?xml version=\"1.0\" encoding=\"UTF-8\"?>"
        "<Response><Say>"
        f"{escaped}"
        "</Say></Response>"
    )
