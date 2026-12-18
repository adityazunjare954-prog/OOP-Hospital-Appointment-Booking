class Patient:
    def __init__(self, patient_id, name, age, phone):
        if not name.strip():
            raise ValueError("Patient name cannot be empty")

        if not 1 <= age <= 120:
            raise ValueError("Invalid patient age")

        if not phone.isdigit() or len(phone) != 10:
            raise ValueError("Phone number must contain 10 digits")

        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.phone = phone

    def to_dict(self):
        return {
            "patient_id": self.patient_id,
            "name": self.name,
            "age": self.age,
            "phone": self.phone
        }