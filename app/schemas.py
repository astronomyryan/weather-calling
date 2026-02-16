"""Pydantic request/response models."""

from pydantic import BaseModel, Field


class UserCreate(BaseModel):
    phone: str = Field(..., example="+15551234567")
    lat: float = Field(..., example=47.6062)
    lon: float = Field(..., example=-122.3321)
    opt_in: bool = Field(True, example=True)


class UserRead(BaseModel):
    id: int
    phone: str
    lat: float
    lon: float
    opt_in: bool

    class Config:
        orm_mode = True


class AlertSummary(BaseModel):
    alert_id: str = Field(..., example="NWS-ID-123")
    event: str = Field(..., example="Severe Thunderstorm Warning")
    severity: str = Field(..., example="Severe")
    headline: str = Field(..., example="Severe Thunderstorm Warning issued")
    sent_at: str = Field(..., example="2026-02-16T12:00:00Z")
