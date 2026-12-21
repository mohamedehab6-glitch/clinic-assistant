"""Doctors and appointments, kept in memory until Session 5 adds a database."""

DOCTORS = {
    1: {"id": 1, "name": "Dr. Mona Adel", "specialty": "dermatology", "fee_egp": 450,
        "days": ["sunday", "tuesday", "thursday"], "times": ["17:00", "18:00", "19:00", "20:00"]},
    2: {"id": 2, "name": "Dr. Karim Hassan", "specialty": "pediatrics", "fee_egp": 400,
        "days": ["saturday", "monday", "wednesday"], "times": ["16:00", "17:00", "18:00", "19:00"]},
}

APPOINTMENTS: dict[str, dict] = {}
