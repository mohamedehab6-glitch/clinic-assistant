import secrets
from typing import Annotated

from fastapi import APIRouter, Header, Path, Request

from app.api.schemas import BookingRequest, BookingResponse, ChatRequest, ChatResponse, Specialty, Weekday
from app.core.errors import ConflictError, NotFoundError, UnavailableError
from app.repositories.clinic import APPOINTMENTS, DOCTORS

router = APIRouter()

Reference = Annotated[str, Path(pattern=r"^NFC-[0-9A-F]{6}$")]
Phone = Annotated[str, Header(alias="X-Patient-Phone", pattern=r"^01[0125]\d{8}$")]


def find_doctor(doctor_id: int) -> dict:
    if doctor_id not in DOCTORS:
        raise NotFoundError("There is no such doctor.")
    return DOCTORS[doctor_id]


def find_booking(reference: str, phone: str) -> dict:
    booking = APPOINTMENTS.get(reference)
    if booking is None or booking["phone"] != phone:  # same answer: don't reveal which references exist
        raise NotFoundError("No appointment matches this reference and phone.")
    return booking


def free_slots(doctor: dict, day: Weekday) -> list[str]:
    if day not in doctor["days"]:
        return []
    taken = {a["time"] for a in APPOINTMENTS.values() if a["doctor_id"] == doctor["id"] and a["day"] == day}
    return [t for t in doctor["times"] if t not in taken]


@router.get("/health")
def health():
    return {"status": "ok"}


@router.post("/chat")
def chat(body: ChatRequest, request: Request) -> ChatResponse:
    try:
        return ChatResponse(reply=request.app.state.answers.answer(body.message))
    except Exception as error:
        raise UnavailableError("The assistant is not available right now.") from error


@router.get("/doctors")
def list_doctors(specialty: Specialty | None = None, day: Weekday | None = None):
    return [d for d in DOCTORS.values()
            if (specialty is None or d["specialty"] == specialty) and (day is None or day in d["days"])]


@router.get("/doctors/{doctor_id}")
def get_doctor(doctor_id: int):
    return find_doctor(doctor_id)


@router.get("/doctors/{doctor_id}/slots")
def slots(doctor_id: int, day: Weekday):
    return {"slots": free_slots(find_doctor(doctor_id), day)}


@router.post("/appointments", status_code=201)
def book(body: BookingRequest) -> BookingResponse:
    doctor = find_doctor(body.doctor_id)
    if body.day not in doctor["days"] or body.time not in doctor["times"]:
        raise NotFoundError("The doctor has no such slot.")
    if body.time not in free_slots(doctor, body.day):
        raise ConflictError("This slot is already booked.")
    reference = f"NFC-{secrets.token_hex(3).upper()}"
    APPOINTMENTS[reference] = body.model_dump()
    return BookingResponse(reference=reference, doctor_name=doctor["name"], day=body.day, time=body.time)


@router.get("/appointments/{reference}")
def get_booking(reference: Reference, phone: Phone) -> BookingResponse:
    b = find_booking(reference, phone)
    return BookingResponse(reference=reference, doctor_name=DOCTORS[b["doctor_id"]]["name"],
                           day=b["day"], time=b["time"])


@router.delete("/appointments/{reference}", status_code=204)
def cancel(reference: Reference, phone: Phone) -> None:
    find_booking(reference, phone)
    del APPOINTMENTS[reference]
