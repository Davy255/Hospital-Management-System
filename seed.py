"""
seed.py – Populates the database with realistic demo data for Jamii Hospital.

Usage:
    python seed.py

Run ONCE after `flask db upgrade` or `flask shell` table creation.
"""

from datetime import date, timedelta, time
from run import app, db
from app import bcrypt
from app.models import (
    Staff, User, Patient, Booking,
    LabReport, BillingPayment, DrugInventory,
    PharmacyPrescription, ShaClaim,
)


def seed():
    with app.app_context():
        # Clear existing data (order matters due to FK constraints)
        ShaClaim.query.delete()
        PharmacyPrescription.query.delete()
        BillingPayment.query.delete()
        LabReport.query.delete()
        Booking.query.delete()
        DrugInventory.query.delete()
        Patient.query.delete()
        User.query.delete()
        Staff.query.delete()
        db.session.commit()

        # ── Staff ──────────────────────────────────────────
        staff_list = [
            Staff(first_name="Amina",   last_name="Ochieng",  age=38, gender="Female", role="Doctor",        email="amina.ochieng@jamii.co.ke"),
            Staff(first_name="Brian",   last_name="Mutua",    age=42, gender="Male",   role="Doctor",        email="brian.mutua@jamii.co.ke"),
            Staff(first_name="Carol",   last_name="Wanjiku",  age=30, gender="Female", role="Nurse",         email="carol.wanjiku@jamii.co.ke"),
            Staff(first_name="David",   last_name="Kiprop",   age=35, gender="Male",   role="Pharmacist",    email="david.kiprop@jamii.co.ke"),
            Staff(first_name="Esther",  last_name="Kamau",    age=29, gender="Female", role="Lab Technician",email="esther.kamau@jamii.co.ke"),
            Staff(first_name="Francis", last_name="Otieno",   age=45, gender="Male",   role="Administrator", email="francis.otieno@jamii.co.ke"),
            Staff(first_name="Grace",   last_name="Njeri",    age=33, gender="Female", role="Receptionist",  email="grace.njeri@jamii.co.ke"),
            Staff(first_name="Hassan",  last_name="Ali",      age=50, gender="Male",   role="Accountant",    email="hassan.ali@jamii.co.ke"),
        ]
        db.session.add_all(staff_list)
        db.session.flush()

        # ── Users (login accounts) ────────────────────────
        pw = bcrypt.generate_password_hash("jamii2024").decode("utf-8")
        user_list = [
            User(staff_id=staff_list[0].staff_id, department="Outpatient", full_name="Amina Ochieng",  phone_number="0712000001", email="amina@jamii.co.ke",   password_hash=pw),
            User(staff_id=staff_list[5].staff_id, department="Admin",      full_name="Francis Otieno", phone_number="0712000006", email="francis@jamii.co.ke", password_hash=pw),
            User(staff_id=staff_list[6].staff_id, department="Reception",  full_name="Grace Njeri",    phone_number="0712000007", email="grace@jamii.co.ke",   password_hash=pw),
            User(staff_id=staff_list[7].staff_id, department="Finance",    full_name="Hassan Ali",     phone_number="0712000008", email="hassan@jamii.co.ke",  password_hash=pw),
        ]
        db.session.add_all(user_list)
        db.session.flush()

        # ── Patients ──────────────────────────────────────
        patients = [
            Patient(first_name="Jane",    last_name="Mwangi",   age=28, gender="Female", contact="0722100001"),
            Patient(first_name="Peter",   last_name="Kamau",    age=45, gender="Male",   contact="0722100002"),
            Patient(first_name="Fatuma",  last_name="Hassan",   age=32, gender="Female", contact="0722100003"),
            Patient(first_name="Samuel",  last_name="Odhiambo", age=60, gender="Male",   contact="0722100004"),
            Patient(first_name="Aisha",   last_name="Baraka",   age=22, gender="Female", contact="0722100005"),
        ]
        db.session.add_all(patients)
        db.session.flush()

        today = date.today()

        # ── Bookings ──────────────────────────────────────
        bookings = [
            Booking(patient_id=patients[0].patient_id, session_date=today,               session_time=time(9, 0),  service="General Consultation", status="CONFIRMED"),
            Booking(patient_id=patients[1].patient_id, session_date=today,               session_time=time(10, 30),service="Blood Pressure Check",  status="COMPLETED"),
            Booking(patient_id=patients[2].patient_id, session_date=today + timedelta(1),session_time=time(8, 0),  service="Antenatal Care",        status="PENDING"),
            Booking(patient_id=patients[3].patient_id, session_date=today + timedelta(2),session_time=time(14, 0), service="Diabetes Review",        status="PENDING"),
            Booking(patient_id=patients[4].patient_id, session_date=today - timedelta(3),session_time=time(11, 0), service="Eye Check",              status="COMPLETED"),
        ]
        db.session.add_all(bookings)
        db.session.flush()

        # ── Lab Reports ───────────────────────────────────
        lab_reports = [
            LabReport(patient_id=patients[1].patient_id, staff_id=staff_list[4].staff_id, report_date=today - timedelta(1), report_detail="Full Blood Count: Haemoglobin 12.5 g/dL. WBC 7.2 x10^9/L. Platelets 250. Within normal range."),
            LabReport(patient_id=patients[3].patient_id, staff_id=staff_list[4].staff_id, report_date=today - timedelta(2), report_detail="Fasting Blood Sugar: 8.9 mmol/L. HbA1c 7.8%. Suggest medication review and dietary counseling."),
            LabReport(patient_id=patients[0].patient_id, staff_id=staff_list[4].staff_id, report_date=today,               report_detail="Urinalysis: No abnormalities detected. Protein negative. Glucose negative."),
        ]
        db.session.add_all(lab_reports)
        db.session.flush()

        # ── Billing ───────────────────────────────────────
        bills = [
            BillingPayment(patient_id=patients[0].patient_id, amount=500,  status="PAID",    payment_method="MPESA", payment_date=today),
            BillingPayment(patient_id=patients[1].patient_id, amount=2500, status="PAID",    payment_method="SHA",   payment_date=today - timedelta(1)),
            BillingPayment(patient_id=patients[2].patient_id, amount=1500, status="PENDING", payment_method="CASH",  payment_date=today),
            BillingPayment(patient_id=patients[3].patient_id, amount=3000, status="PARTIAL", payment_method="SHA",   payment_date=today - timedelta(2)),
            BillingPayment(patient_id=patients[4].patient_id, amount=800,  status="PAID",    payment_method="MPESA", payment_date=today - timedelta(3)),
        ]
        db.session.add_all(bills)
        db.session.flush()

        # ── Drug Inventory ────────────────────────────────
        drugs = [
            DrugInventory(staff_id=staff_list[3].staff_id, drug_name="Amoxicillin 500mg",    expiry_date=today + timedelta(365),    manufacturer="Dawa Ltd",     supplier="Medpharm KE",  quantity=500),
            DrugInventory(staff_id=staff_list[3].staff_id, drug_name="Metformin 500mg",       expiry_date=today + timedelta(180),    manufacturer="Regal Pharma", supplier="Synmed KE",    quantity=300),
            DrugInventory(staff_id=staff_list[3].staff_id, drug_name="Paracetamol 500mg",     expiry_date=today + timedelta(730),    manufacturer="Beta Health",  supplier="Medpharm KE",  quantity=1000),
            DrugInventory(staff_id=staff_list[3].staff_id, drug_name="Amlodipine 5mg",        expiry_date=today + timedelta(400),    manufacturer="Regal Pharma", supplier="Synmed KE",    quantity=200),
            DrugInventory(staff_id=staff_list[3].staff_id, drug_name="ORS Sachets",           expiry_date=today + timedelta(25),     manufacturer="UNICEF Suppl", supplier="GoK Medical",  quantity=50),   # expiring soon
            DrugInventory(staff_id=staff_list[3].staff_id, drug_name="Folic Acid 5mg",        expiry_date=today + timedelta(500),    manufacturer="Dawa Ltd",     supplier="Medpharm KE",  quantity=8),    # low stock
        ]
        db.session.add_all(drugs)
        db.session.flush()

        # ── Prescriptions ─────────────────────────────────
        prescriptions = [
            PharmacyPrescription(patient_id=patients[0].patient_id, drug_id=drugs[2].drug_id, staff_id=staff_list[0].staff_id, payment_id=bills[0].payment_id, dose="1 tablet TID for 3 days"),
            PharmacyPrescription(patient_id=patients[1].patient_id, drug_id=drugs[3].drug_id, staff_id=staff_list[1].staff_id, payment_id=bills[1].payment_id, dose="1 tablet OD (morning)"),
            PharmacyPrescription(patient_id=patients[3].patient_id, drug_id=drugs[1].drug_id, staff_id=staff_list[0].staff_id, payment_id=bills[3].payment_id, dose="1 tablet BD with meals"),
        ]
        db.session.add_all(prescriptions)
        db.session.flush()

        # ── SHA Claims ────────────────────────────────────
        sha_claims = [
            ShaClaim(
                patient_id=patients[1].patient_id, payment_id=bills[1].payment_id,
                sha_member_no="SHA-001-2024", claim_reference="SHA-REF-0001",
                coverage_type="FULL", amount_claimed=2500, amount_approved=2500,
                claim_status="APPROVED", claim_date=today - timedelta(1),
                processed_date=today,
            ),
            ShaClaim(
                patient_id=patients[3].patient_id, payment_id=bills[3].payment_id,
                sha_member_no="SHA-002-2024", claim_reference="SHA-REF-0002",
                coverage_type="PARTIAL", amount_claimed=3000, amount_approved=None,
                claim_status="UNDER_REVIEW", claim_date=today - timedelta(2),
            ),
        ]
        db.session.add_all(sha_claims)
        db.session.commit()

        print("✅ Database seeded successfully!")
        print(f"   Staff:         {len(staff_list)}")
        print(f"   Users:         {len(user_list)}")
        print(f"   Patients:      {len(patients)}")
        print(f"   Bookings:      {len(bookings)}")
        print(f"   Lab Reports:   {len(lab_reports)}")
        print(f"   Billing:       {len(bills)}")
        print(f"   Drugs:         {len(drugs)}")
        print(f"   Prescriptions: {len(prescriptions)}")
        print(f"   SHA Claims:    {len(sha_claims)}")
        print()
        print("Default login for all users: password = jamii2024")
        print("Login emails: amina@jamii.co.ke / francis@jamii.co.ke / grace@jamii.co.ke / hassan@jamii.co.ke")


if __name__ == "__main__":
    seed()
