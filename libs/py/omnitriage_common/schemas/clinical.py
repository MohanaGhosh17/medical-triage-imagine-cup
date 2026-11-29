from datetime import datetime
from enum import IntEnum
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class TriageLevel(IntEnum):
    """Ordinal placeholder; clinical assignment requires validated policy and clinician review."""

    LEVEL_1 = 1
    LEVEL_2 = 2
    LEVEL_3 = 3
    LEVEL_4 = 4
    LEVEL_5 = 5


class Vitals(BaseModel):
    model_config = ConfigDict(extra="forbid")

    observed_at: datetime
    heart_rate_bpm: float | None = Field(default=None, ge=0)
    respiratory_rate_per_min: float | None = Field(default=None, ge=0)
    systolic_bp_mmhg: float | None = Field(default=None, ge=0)
    oxygen_saturation_pct: float | None = Field(default=None, ge=0, le=100)
    temperature_c: float | None = None


class PatientRecord(BaseModel):
    model_config = ConfigDict(extra="forbid")

    patient_id: str
    display_name: str | None = None
    date_of_birth: datetime | None = None
    vitals: list[Vitals] = Field(default_factory=list)


class ESIResult(BaseModel):
    model_config = ConfigDict(extra="forbid")

    suggested_level: TriageLevel
    rationale: str
    requires_clinician_review: Literal[True] = True


class RiskResult(BaseModel):
    model_config = ConfigDict(extra="forbid")

    suggested_level: TriageLevel
    confidence: float = Field(ge=0, le=1)
    reasons: list[str] = Field(default_factory=list)
    requires_clinician_review: Literal[True] = True
