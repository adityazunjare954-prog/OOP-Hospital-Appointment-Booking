from hospital import Doctor, Patient, Hospital


hospital = Hospital()


def main():
    while True:
        print("\n===== HOSPITAL APPOINTMENT SYSTEM =====")
        print("1. Book Appointment")
        print("2. View Appointments")
        print("3. Cancel Appointment")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                patient_name = input("Patient name: ").strip()
                age = int(input("Patient age: "))
                phone = input("Phone number: ").strip()

                doctor_name = input("Doctor name: ").strip()
                specialization = input("Specialization: ").strip()

                date = input("Date (YYYY-MM-DD): ").strip()
                time = input("Time (HH:MM): ").strip()

                patient = Patient(1, patient_name, age, phone)
                doctor = Doctor(1, doctor_name, specialization)

                appointment = hospital.book_appointment(
                    patient, doctor, date, time
                )

                print("\nAppointment booked successfully!")
                print("Appointment ID:", appointment.appointment_id)

            elif choice == "2":
                appointments = hospital.view_appointments()

                if not appointments:
                    print("No appointments found.")
                else:
                    for a in appointments:
                        print("\nAppointment ID:", a.appointment_id)
                        print("Patient:", a.patient.name)
                        print("Doctor:", a.doctor.name)
                        print("Date:", a.date)
                        print("Time:", a.time)
                        print("Status:", a.status)

            elif choice == "3":
                appointment_id = int(
                    input("Enter appointment ID: ")
                )

                hospital.cancel_appointment(appointment_id)
                print("Appointment cancelled successfully!")

            elif choice == "4":
                print("Thank you for using the system!")
                break

            else:
                print("Invalid choice. Please select 1 to 4.")

        except (ValueError, OSError) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()