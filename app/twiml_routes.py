"""TwiML routes for Twilio callbacks."""

import html

from fastapi import APIRouter
from fastapi.responses import Response

router = APIRouter()


@router.get("/twiml/alert/{alert_id}")
def twiml_alert(alert_id: str, text: str | None = None):
    message = text or (
        "Alert from National Weather Service. Please take appropriate action."
    )
    message = html.escape(message)
    xml = (
        "<?xml version=\"1.0\" encoding=\"UTF-8\"?>"
        "<Response><Say>"
        f"{message}"
        "</Say></Response>"
    )
    return Response(content=xml, media_type="text/xml")
