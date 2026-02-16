# weather-calling

Minimal MVP that polls National Weather Service alerts and places Twilio calls to opted-in users.

## Quickstart

1. Install dependencies:

	pip install -r requirements.txt

2. Copy env template and set Twilio creds:

	cp .env.example .env

3. Run migrations:

	alembic upgrade head

4. Start the API:

	uvicorn app.main:app --reload --port 8000

5. In another terminal, start the poller:

	python worker/poller.py

6. Register a user:

	curl -X POST http://127.0.0.1:8000/users \
	  -H "Content-Type: application/json" \
	  -d '{"phone":"+15551234567","lat":34.4208,"lon":-119.6982,"opt_in":true}'

## Requirements

- Python 3.11+ (3.12 recommended)
- A Twilio account with a purchased phone number

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

	pip install -r requirements.txt

3. Copy the environment template and fill in values:

	cp .env.example .env

Keep your real credentials only in `.env` (it is gitignored). Do not commit it.

Example `.env` values:

TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_FROM_NUMBER=+15551234567
USER_AGENT_EMAIL=you@example.com

4. Run database migrations:

	alembic upgrade head

## Run the API

uvicorn app.main:app --reload --port 8000

## Run the Poller

python worker/poller.py

## Create a User

Use the API to register a phone number and location:

curl -X POST http://127.0.0.1:8000/users \
	-H "Content-Type: application/json" \
	-d '{"phone":"+15551234567","lat":34.4208,"lon":-119.6982,"opt_in":true}'

PowerShell equivalent:

Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/users -ContentType "application/json" -Body '{"phone":"+15551234567","lat":34.4208,"lon":-119.6982,"opt_in":true}'

## Twilio Notes

- Purchase a Twilio number and set `TWILIO_FROM_NUMBER` in `.env`.
- Set `TWILIO_ACCOUNT_SID` and `TWILIO_AUTH_TOKEN` in `.env`.
- Trial accounts can only call verified destination numbers. Verify the number
	in the Twilio Console to allow calls.

### Inline TwiML Calls (default)

This project uses inline TwiML by default, so you do not need a public URL for
Twilio to fetch call instructions.

### Optional: Public TwiML URL

If you want to use a hosted TwiML endpoint instead, set `TWIML_BASE_URL` to a
public URL (ngrok, cloudflared, etc.) and update the poller to use
`text_to_twiml_url()`.

## Troubleshooting

- If the poller logs only the startup message, it is idle and waiting for the
	next cycle or new alerts.
- If you need to re-trigger calls for the same alert, clear the `sent_alerts`
	table and restart the poller.

## Production Considerations

- Migrate to Postgres/PostGIS for spatial queries and scale.
- Centralize ingestion and fan-out instead of per-user polling.
- Add rate limiting and retries for the NWS API.
- Ensure TCPA compliance, opt-in tracking, and opt-out workflows.
- Add monitoring, alerting, and delivery logs.
