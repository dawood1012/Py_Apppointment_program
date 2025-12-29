from models import Patient, Appointment
from storage import init_file, save_appointment, list_appointments

def main():
    init_file()

    print("\n=== Patient Appointment System ===")
    print("1. Add appointment")
    print("2. View all appointments")

    choice = input("Choose option: ")

    try:
        if choice == "1":
            pid = input("Patient ID: ").strip()
            name = input("Patient Name: ").strip()
            age = input("Patient Age: ").strip()
            date = input("Date (YYYY-MM-DD): ").strip()
            time = input("Time (HH:MM): ").strip()

            patient = Patient(pid, name, age)
            appointment = Appointment(pid, date, time)

            save_appointment(patient, appointment)
            print("✅ Appointment saved successfully")

        elif choice == "2":
            df = list_appointments()
            if df.empty:
                print("No appointments found.")
            else:
                print(df)

        else:
            print("Invalid option")

    except ValueError as e:
        print(f"❌ Error: {e}")
    except Exception as e:
        print("❌ Something went wrong:", e)

if __name__ == "__main__":
    main()
