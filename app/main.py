"""FastAPI entrypoint."""

import logging
import os

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from .db import get_db
from .models import User
from .schemas import UserCreate, UserRead
from .twiml_routes import router as twiml_router

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Weather Calling")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost", "http://127.0.0.1:8000", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(twiml_router)


@app.on_event("startup")
def on_startup():
    database_url = os.getenv("DATABASE_URL", "sqlite:///./data.db")
    poll_interval = os.getenv("POLL_INTERVAL_SECONDS", "30")
    logger.info("DATABASE_URL=%s", database_url)
    logger.info("POLL_INTERVAL_SECONDS=%s", poll_interval)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/users", response_model=UserRead)
def create_user(payload: UserCreate, db: Session = Depends(get_db)):
    # Store explicit consent metadata here if needed for compliance.
    user = User(
        phone=payload.phone,
        lat=payload.lat,
        lon=payload.lon,
        opt_in=payload.opt_in,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@app.post("/users/{user_id}/optout", response_model=UserRead)
def opt_out(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user.opt_in = False
    db.commit()
    db.refresh(user)
    return user
