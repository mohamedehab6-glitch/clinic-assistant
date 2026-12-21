from enum import StrEnum

from pydantic import BaseModel, Field


class Weekday(StrEnum):
    SATURDAY = "saturday"
    SUNDAY = "sunday"
    MONDAY = "monday"
    TUESDAY = "tuesday"
    WEDNESDAY = "wednesday"
    THURSDAY = "thursday"
    FRIDAY = "friday"


class Specialty(StrEnum):
    DERMATOLOGY = "dermatology"
    PEDIATRICS = "pediatrics"


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=1000)


class ChatResponse(BaseModel):
    reply: str


class BookingRequest(BaseModel):
    doctor_id: int
    day: Weekday
    time: str = Field(pattern=r"^([01]\d|2[0-3]):[0-5]\d$")
    patient_name: str = Field(min_length=2, max_length=80)
    phone: str = Field(pattern=r"^01[0125]\d{8}$")


class BookingResponse(BaseModel):
    reference: str
    doctor_name: str
    day: Weekday
    time: str
