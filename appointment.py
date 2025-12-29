class Appointment:
    def __init__(self, patient_id, date, time):
        self.patient_id = patient_id
        self.date = date
        self.time = time

    def to_dict(self):
        return {
            "patient_id": self.patient_id,
            "date": self.date,
            "time": self.time
        }
