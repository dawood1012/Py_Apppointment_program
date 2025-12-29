import pandas as pd
import os

FILE_NAME = "data.csv"

def init_file():
    if not os.path.exists(FILE_NAME):
        df = pd.DataFrame(columns=["patient_id", "name", "age", "date", "time"])
        df.to_csv(FILE_NAME, index=False)

def save_appointment(patient, appointment):
    df = pd.read_csv(FILE_NAME)
    new_row = {
        "patient_id": patient.patient_id,
        "name": patient.name,
        "age": patient.age,
        "date": appointment.date,
        "time": appointment.time
    }
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    df.to_csv(FILE_NAME, index=False)

def list_appointments():
    df = pd.read_csv(FILE_NAME)
    return df
