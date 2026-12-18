import pytest
from datetime import date, timedelta

from hospital import Doctor, Patient, Hospital


@pytest.fixture
def hospital(tmp_path):
    return Hospital(tmp_path / "appointments.json")


@pytest.fixture
def patient():
    return Patient(1, "Aditya", 20, "9876543210")


@pytest.fixture
def doctor():
    return Doctor(1, "Pooja", "General Physician")


def future_date():
    return (date.today() + timedelta(days=1)).isoformat()


def test_create_patient(patient):
    assert patient.name == "Aditya"


def test_invalid_patient_age():
    with pytest.raises(ValueError):
        Patient(1, "Aditya", 150, "9876543210")


def test_invalid_phone():
    with pytest.raises(ValueError):
        Patient(1, "Aditya", 20, "123")


def test_create_doctor(doctor):
    assert doctor.name == "Pooja"


def test_book_appointment(hospital, patient, doctor):
    appointment = hospital.book_appointment(
        patient, doctor, future_date(), "12:00"
    )
    assert appointment.status == "Booked"


def test_view_appointments(hospital, patient, doctor):
    hospital.book_appointment(
        patient, doctor, future_date(), "12:00"
    )
    assert len(hospital.view_appointments()) == 1


def test_cancel_appointment(hospital, patient, doctor):
    appointment = hospital.book_appointment(
        patient, doctor, future_date(), "12:00"
    )
    hospital.cancel_appointment(appointment.appointment_id)

    assert appointment.status == "Cancelled"


def test_duplicate_doctor_booking(hospital, patient, doctor):
    hospital.book_appointment(
        patient, doctor, future_date(), "12:00"
    )

    with pytest.raises(ValueError):
        hospital.book_appointment(
            patient, doctor, future_date(), "12:00"
        )


def test_invalid_date(hospital, patient, doctor):
    with pytest.raises(ValueError):
        hospital.book_appointment(
            patient, doctor, "invalid-date", "12:00"
        )


def test_past_date(hospital, patient, doctor):
    yesterday = (date.today() - timedelta(days=1)).isoformat()

    with pytest.raises(ValueError):
        hospital.book_appointment(
            patient, doctor, yesterday, "12:00"
        )


def test_appointment_persistence(tmp_path, patient, doctor):
    path = tmp_path / "appointments.json"

    first = Hospital(path)
    first.book_appointment(
        patient, doctor, future_date(), "12:00"
    )

    second = Hospital(path)

    assert len(second.view_appointments()) == 1


def test_cancel_missing_appointment(hospital):
    with pytest.raises(ValueError):
        hospital.cancel_appointment(999)