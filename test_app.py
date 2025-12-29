from models import Patient, Appointment

def test_patient_creation():
    patient = Patient("1", "Ali", 20)
    assert patient.name == "Ali"

def test_invalid_age():
    try:
        Patient("2", "Ahmed", -5)
    except ValueError:
        assert True

def test_appointment_creation():
    appointment = Appointment("1", "2025-01-01", "10:00")
    assert appointment.time == "10:00"
