from datetime import datetime


class Appointment:
    def __init__(
        self, appointment_id, patient, doctor, date, time,
        status="Booked"
    ):
        try:
            appointment_date = datetime.strptime(date, "%Y-%m-%d")
            datetime.strptime(time, "%H:%M")
        except ValueError:
            raise ValueError("Invalid date or time format")

        if appointment_date.date() < datetime.today().date():
            raise ValueError("Cannot book an appointment in the past")

        self.appointment_id = appointment_id
        self.patient = patient
        self.doctor = doctor
        self.date = date
        self.time = time
        self.status = status

    def cancel(self):
        if self.status == "Cancelled":
            raise ValueError("Appointment already cancelled")

        self.status = "Cancelled"

    def to_dict(self):
        return {
            "appointment_id": self.appointment_id,
            "patient": self.patient.to_dict(),
            "doctor": self.doctor.to_dict(),
            "date": self.date,
            "time": self.time,
            "status": self.status
        }