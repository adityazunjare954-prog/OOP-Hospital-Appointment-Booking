import json
from pathlib import Path

from .doctor import Doctor
from .patient import Patient
from .appointment import Appointment


class Hospital:
    def __init__(self, filename="data/appointments.json"):
        self.filename = Path(filename)
        self.filename.parent.mkdir(parents=True, exist_ok=True)
        self.appointments = []
        self.load_appointments()

    def load_appointments(self):
        if not self.filename.exists():
            self.save_appointments()
            return

        try:
            data = json.loads(
                self.filename.read_text(encoding="utf-8")
            )

            for item in data:
                patient_data = item["patient"]
                doctor_data = item["doctor"]

                patient = Patient(**patient_data)
                doctor = Doctor(**doctor_data)

                appointment = Appointment(
                    item["appointment_id"],
                    patient,
                    doctor,
                    item["date"],
                    item["time"],
                    item["status"]
                )

                self.appointments.append(appointment)

        except (json.JSONDecodeError, KeyError, TypeError, ValueError) as e:
            raise ValueError(
                f"Could not load appointment data: {e}"
            ) from e

    def save_appointments(self):
        data = [
            appointment.to_dict()
            for appointment in self.appointments
        ]

        self.filename.write_text(
            json.dumps(data, indent=4),
            encoding="utf-8"
        )

    def book_appointment(self, patient, doctor, date, time):
        for appointment in self.appointments:
            if (
                appointment.doctor.doctor_id == doctor.doctor_id
                and appointment.date == date
                and appointment.time == time
                and appointment.status == "Booked"
            ):
                raise ValueError("Doctor is already booked at this time")

        appointment_id = max(
            (a.appointment_id for a in self.appointments),
            default=0
        ) + 1

        appointment = Appointment(
            appointment_id, patient, doctor, date, time
        )

        self.appointments.append(appointment)
        self.save_appointments()

        return appointment

    def view_appointments(self):
        return self.appointments

    def cancel_appointment(self, appointment_id):
        for appointment in self.appointments:
            if appointment.appointment_id == appointment_id:
                appointment.cancel()
                self.save_appointments()
                return True

        raise ValueError("Appointment not found")