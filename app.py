"""
Google Sheets Integration Module
Handles all CRUD operations for appointment data stored in Google Sheets
"""

# Replace the top imports with a guarded import and installer helper
import sys
import subprocess

try:
    import gspread
    from google.oauth2.service_account import Credentials
    from datetime import datetime, timedelta
    import os
except Exception as _import_err:
    print("Missing required Python packages for this script.")
    print("")
    print("To install required packages, run:")
    print(f"  {sys.executable} -m pip install gspread google-auth")
    print("")
    print("Or run this script with the --install flag to attempt automatic installation:")
    print(f"  {sys.executable} {sys.argv[0]} --install")
    # If user asked for automatic install, try to install and instruct to re-run
    if '--install' in sys.argv:
        try:
            print("Attempting to install packages...")
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'gspread', 'google-auth'])
            print("Installation complete. Please re-run the script.")
        except Exception as ex:
            print("Automatic installation failed:", ex)
    sys.exit(1)

class SheetsManager:
    """
    Manager for Google Sheets database operations
    Handles appointments, doctors, and patient data
    """

    def __init__(self, credentials_file='credentials.json', spreadsheet_name='MedicalAppointments'):
        """
        Initialize Google Sheets connection

        Args:
            credentials_file (str): Path to service account credentials
            spreadsheet_name (str): Name of the Google Sheets spreadsheet
        """
        try:
            # Define the scope
            scope = [
                'https://www.googleapis.com/auth/spreadsheets',
                'https://www.googleapis.com/auth/drive'
            ]

            # Authenticate using google-auth
            creds = Credentials.from_service_account_file(
                credentials_file, scopes=scope
            )

            self.client = gspread.authorize(creds)

            # Open spreadsheet
            self.spreadsheet = self.client.open(spreadsheet_name)

            # Get worksheets
            self.appointments_sheet = self.spreadsheet.worksheet('Appointments')
            self.doctors_sheet = self.spreadsheet.worksheet('Doctors')
            self.patients_sheet = self.spreadsheet.worksheet('Patients')

            print(f"âœ“ Google Sheets connected: {spreadsheet_name}")

        except Exception as e:
            print(f"âœ— Error connecting to Google Sheets: {str(e)}")
            raise

    # ===================================
    # Appointment Operations
    # ===================================

    def get_all_appointments(self):
        """Get all appointments from sheet"""
        try:
            records = self.appointments_sheet.get_all_records()
            return records
        except Exception as e:
            print(f"Error getting appointments: {str(e)}")
            return []

    def get_appointment(self, appointment_id):
        """Get specific appointment by ID"""
        try:
            appointments = self.get_all_appointments()
            for apt in appointments:
                if apt.get('ID') == appointment_id:
                    return apt
            return None
        except Exception as e:
            print(f"Error getting appointment: {str(e)}")
            return None

    def create_appointment(self, appointment_data):
        """
        Create new appointment

        Args:
            appointment_data (dict): Appointment details

        Returns:
            str: Appointment ID
        """
        try:
            # Generate appointment ID
            appointment_id = f"APT-{datetime.now().strftime('%Y%m%d%H%M%S')}"

            # Prepare row data
            row = [
                appointment_id,
                appointment_data.get('doctor', ''),
                appointment_data.get('patient', ''),
                appointment_data.get('date', ''),
                appointment_data.get('time', ''),
                appointment_data.get('status', 'pending'),
                datetime.now().isoformat(),
                appointment_data.get('notes', '')
            ]

            # Append to sheet
            self.appointments_sheet.append_row(row)

            print(f"âœ“ Appointment created: {appointment_id}")
            return appointment_id

        except Exception as e:
            print(f"Error creating appointment: {str(e)}")
            raise

    def update_appointment(self, appointment_id, updates):
        """
        Update existing appointment

        Args:
            appointment_id (str): Appointment ID
            updates (dict): Fields to update
        """
        try:
            # Find appointment row
            cell = self.appointments_sheet.find(appointment_id)
            if not cell:
                raise ValueError(f"Appointment {appointment_id} not found")

            row_num = cell.row

            # Get column indices
            headers = self.appointments_sheet.row_values(1)

            # Update each field
            for field, value in updates.items():
                if field.capitalize() in headers:
                    col_num = headers.index(field.capitalize()) + 1
                    self.appointments_sheet.update_cell(row_num, col_num, value)

            print(f"âœ“ Appointment updated: {appointment_id}")

        except Exception as e:
            print(f"Error updating appointment: {str(e)}")
            raise

    def cancel_appointment(self, appointment_id):
        """Cancel appointment by setting status to cancelled"""
        try:
            self.update_appointment(appointment_id, {'status': 'cancelled'})
            print(f"âœ“ Appointment cancelled: {appointment_id}")
        except Exception as e:
            print(f"Error cancelling appointment: {str(e)}")
            raise

    def check_slot_availability(self, doctor, date, time):
        """
        Check if a time slot is available

        Args:
            doctor (str): Doctor name
            date (str): Appointment date (YYYY-MM-DD)
            time (str): Appointment time (HH:MM)

        Returns:
            bool: True if available, False otherwise
        """
        try:
            appointments = self.get_all_appointments()

            for apt in appointments:
                if (apt.get('Doctor') == doctor and 
                    apt.get('Date') == date and 
                    apt.get('Time') == time and
                    apt.get('Status') not in ['cancelled', 'completed']):
                    return False

            return True

        except Exception as e:
            print(f"Error checking availability: {str(e)}")
            return False

    def get_available_slots(self, doctor, date):
        """
        Get all available time slots for a doctor on a specific date

        Args:
            doctor (str): Doctor name
            date (str): Date (YYYY-MM-DD)

        Returns:
            list: Available time slots
        """
        try:
            # Standard time slots (9 AM - 5 PM, hourly)
            all_slots = [
                '09:00', '10:00', '11:00', '12:00',
                '13:00', '14:00', '15:00', '16:00', '17:00'
            ]

            appointments = self.get_all_appointments()
            booked_slots = [
                apt.get('Time') for apt in appointments
                if apt.get('Doctor') == doctor and 
                   apt.get('Date') == date and
                   apt.get('Status') not in ['cancelled', 'completed']
            ]

            available = [slot for slot in all_slots if slot not in booked_slots]
            return available

        except Exception as e:
            print(f"Error getting available slots: {str(e)}")
            return []

    # ===================================
    # Doctor Operations
    # ===================================

    def get_all_doctors(self):
        """Get all doctors"""
        try:
            records = self.doctors_sheet.get_all_records()
            return records
        except Exception as e:
            print(f"Error getting doctors: {str(e)}")
            return []

    def get_doctor(self, doctor_name):
        """Get specific doctor by name"""
        try:
            doctors = self.get_all_doctors()
            for doc in doctors:
                if doc.get('Name') == doctor_name:
                    return doc
            return None
        except Exception as e:
            print(f"Error getting doctor: {str(e)}")
            return None

    def get_doctors_by_specialty(self, specialty):
        """Get doctors filtered by specialty"""
        try:
            doctors = self.get_all_doctors()
            filtered = [doc for doc in doctors if doc.get('Specialty') == specialty]
            return filtered
        except Exception as e:
            print(f"Error getting doctors by specialty: {str(e)}")
            return []

    # ===================================
    # Patient Operations
    # ===================================

    def get_patient(self, patient_name):
        """Get patient information"""
        try:
            patients = self.patients_sheet.get_all_records()
            for patient in patients:
                if patient.get('Name') == patient_name:
                    return patient
            return None
        except Exception as e:
            print(f"Error getting patient: {str(e)}")
            return None

    def create_patient(self, patient_data):
        """Create new patient record"""
        try:
            row = [
                patient_data.get('name', ''),
                patient_data.get('email', ''),
                patient_data.get('phone', ''),
                datetime.now().isoformat()
            ]

            self.patients_sheet.append_row(row)
            print(f"âœ“ Patient created: {patient_data.get('name')}")

        except Exception as e:
            print(f"Error creating patient: {str(e)}")
            raise

# Modify the __main__ section to support --install (replace the final block)
if __name__ == '__main__':
    # If user explicitly requested installation, run installer and exit
    if '--install' in sys.argv:
        try:
            print("Installing required packages...")
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'gspread', 'google-auth'])
            print("Installation finished. Re-run the script without --install.")
        except Exception as ex:
            print("Automatic installation failed:", ex)
        sys.exit(0)

    # Test the Sheets manager
    # sheets = SheetsManager()

    # Example: Create appointment
    # appointment_data = {
    #     'doctor': 'Dr. Smith',
    #     'patient': 'John Doe',
    #     'date': '2025-10-28',
    #     'time': '10:00',
    #     'status': 'confirmed',
    #     'notes': 'Regular checkup'
    # }
    # 
    # apt_id = sheets.create_appointment(appointment_data)
    # print(f"Created appointment: {apt_id}")

    # Example: Check availability
    # available = sheets.check_slot_availability('Dr. Smith', '2025-10-28', '10:00')
    # print(f"Slot available: {available}")

    # Example: Get available slots
    # slots = sheets.get_available_slots('Dr. Smith', '2025-10-28')
    # print(f"Available slots: {slots}")

    print("Sheets Manager module loaded successfully")