class Patient:
    def __init__(self, patient_id, name, age):
        if not patient_id or not name:
            raise ValueError("Patient ID and Name are required")
        if int(age) <= 0:
            raise ValueError("Age must be positive")

        self.patient_id = patient_id
        self.name = name
        self.age = int(age)


class Appointment:
    def __init__(self, patient_id, date, time):
        if not date or not time:
            raise ValueError("Date and Time are required")

        self.patient_id = patient_id
        self.date = date
        self.time = time
