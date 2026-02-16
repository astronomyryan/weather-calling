"""Background poller for NWS alerts."""

import logging
import os
import sys
import time

from dotenv import load_dotenv

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from app.db import SessionLocal
from app.geo import point_in_alert
from app.models import SentAlert, User
from app.nws_client import fetch_alerts_for_point, normalize_alert
from app.twilio_client import place_call, text_to_twiml

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

POLL_INTERVAL_SECONDS = int(os.getenv("POLL_INTERVAL_SECONDS", "30"))


def build_alert_text(alert: dict) -> str:
    event = alert.get("event") or "Weather alert"
    severity = alert.get("severity") or "Unknown"
    headline = alert.get("headline") or "No headline provided"
    return (
        f"Alert from National Weather Service: {event}. "
        f"Severity: {severity}. Headline: {headline}. "
        "Please take appropriate action and follow local instructions."
    )


def run_once():
    db = SessionLocal()
    try:
        users = db.query(User).filter(User.opt_in.is_(True)).all()
        for user in users:
            try:
                features = fetch_alerts_for_point(user.lat, user.lon)
                for feature in features:
                    alert = normalize_alert(feature)
                    alert_id = alert.get("id")
                    if not alert_id:
                        continue

                    geometry = alert.get("geometry")
                    if geometry and not point_in_alert(user.lat, user.lon, geometry):
                        continue

                    exists = (
                        db.query(SentAlert)
                        .filter(
                            SentAlert.alert_id == alert_id,
                            SentAlert.user_id == user.id,
                        )
                        .first()
                    )
                    if exists:
                        continue

                    text = build_alert_text(alert)
                    twiml = text_to_twiml(text)
                    place_call(user.phone, twiml=twiml)

                    sent = SentAlert(alert_id=alert_id, user_id=user.id)
                    db.add(sent)
                    db.commit()
            except Exception as exc:
                logger.exception("User %s poll failed: %s", user.id, exc)
                db.rollback()
    finally:
        db.close()


def main():
    logger.info("Starting poller with interval %s seconds", POLL_INTERVAL_SECONDS)
    while True:
        run_once()
        time.sleep(POLL_INTERVAL_SECONDS)


if __name__ == "__main__":
    main()
