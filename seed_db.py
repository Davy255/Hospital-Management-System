"""
Seed database with sample data for testing
"""
from app import create_app, db, bcrypt
from app.models import Staff, User, Patient, Booking, LabReport, BillingPayment, DrugInventory, PharmacyPrescription, ShaClaim
from datetime import date, time

app = create_app()

with app.app_context():
    # Clear existing data
    db.session.query(ShaClaim).delete()
    db.session.query(PharmacyPrescription).delete()
    db.session.query(DrugInventory).delete()
    db.session.query(BillingPayment).delete()
    db.session.query(LabReport).delete()
    db.session.query(Booking).delete()
    db.session.query(Patient).delete()
    db.session.query(User).delete()
    db.session.query(Staff).delete()
    
    # Create sample staff
    staff1 = Staff(
        first_name="John",
        last_name="Doctor",
        age=45,
        gender="Male",
        role="Doctor",
        email="john.doctor@hospital.com"
    )
    staff2 = Staff(
        first_name="Sarah",
        last_name="Nurse",
        age=32,
        gender="Female",
        role="Nurse",
        email="sarah.nurse@hospital.com"
    )
    staff3 = Staff(
        first_name="Mike",
        last_name="Pharmacist",
        age=38,
        gender="Male",
        role="Pharmacist",
        email="mike.pharmacist@hospital.com"
    )
    
    db.session.add_all([staff1, staff2, staff3])
    db.session.commit()
    
    # Create more sample staff for different roles
    staff4 = Staff(
        first_name="Emma",
        last_name="Finance",
        age=40,
        gender="Female",
        role="Finance Officer",
        email="emma.finance@hospital.com"
    )
    staff5 = Staff(
        first_name="David",
        last_name="Receptionist",
        age=28,
        gender="Male",
        role="Receptionist",
        email="david.receptionist@hospital.com"
    )
    
    db.session.add_all([staff4, staff5])
    db.session.commit()
    
    # Create sample users with roles
    hashed_pwd = bcrypt.generate_password_hash("password123").decode("utf-8")
    
    user1 = User(
        staff_id=staff1.staff_id,
        role="doctor",
        department="Cardiology",
        full_name="Dr. John Doctor",
        phone_number="0712345678",
        email="doctor@hospital.com",
        password_hash=hashed_pwd
    )
    user2 = User(
        staff_id=staff2.staff_id,
        role="nurse",
        department="ICU",
        full_name="Nurse Sarah",
        phone_number="0798765432",
        email="nurse@hospital.com",
        password_hash=hashed_pwd
    )
    user3 = User(
        staff_id=staff3.staff_id,
        role="pharmacist",
        department="Pharmacy",
        full_name="Pharmacist Mike",
        phone_number="0711223344",
        email="pharmacist@hospital.com",
        password_hash=hashed_pwd
    )
    user4 = User(
        staff_id=staff4.staff_id,
        role="finance",
        department="Finance",
        full_name="Emma Finance",
        phone_number="0745678901",
        email="finance@hospital.com",
        password_hash=hashed_pwd
    )
    user5 = User(
        staff_id=staff5.staff_id,
        role="receptionist",
        department="Reception",
        full_name="David Receptionist",
        phone_number="0756789012",
        email="receptionist@hospital.com",
        password_hash=hashed_pwd
    )
    
    db.session.add_all([user1, user2, user3, user4, user5])
    db.session.commit()
    
    # Create sample patients
    patient1 = Patient(
        user_id=user1.user_id,
        first_name="James",
        last_name="Smith",
        age=55,
        gender="Male",
        contact="0722111222"
    )
    patient2 = Patient(
        user_id=user1.user_id,
        first_name="Mary",
        last_name="Johnson",
        age=42,
        gender="Female",
        contact="0733222333"
    )
    
    db.session.add_all([patient1, patient2])
    db.session.commit()
    
    # Create sample booking
    booking1 = Booking(
        patient_id=patient1.patient_id,
        staff_id=staff1.staff_id,
        session_date=date.today(),
        session_time=time(10, 30),
        service="General Checkup",
        status="CONFIRMED"
    )
    
    db.session.add(booking1)
    db.session.commit()
    
    # Create sample billing
    billing1 = BillingPayment(
        patient_id=patient1.patient_id,
        amount=5000.00,
        status="COMPLETED",
        payment_method="CASH",
        payment_date=date.today()
    )
    
    db.session.add(billing1)
    db.session.commit()
    
    # Create sample drugs
    drug1 = DrugInventory(
        staff_id=staff3.staff_id,
        drug_name="Paracetamol",
        expiry_date=date(2026, 12, 31),
        manufacturer="Cipla Ltd",
        supplier="MedSupply Co",
        quantity=100
    )
    drug2 = DrugInventory(
        staff_id=staff3.staff_id,
        drug_name="Amoxicillin",
        expiry_date=date(2026, 10, 31),
        manufacturer="GSK",
        supplier="MedSupply Co",
        quantity=50
    )
    
    db.session.add_all([drug1, drug2])
    db.session.commit()
    
    # Create sample prescription
    prescription1 = PharmacyPrescription(
        patient_id=patient1.patient_id,
        drug_id=drug1.drug_id,
        staff_id=staff3.staff_id,
        payment_id=billing1.payment_id,
        dose="500mg twice daily"
    )
    
    db.session.add(prescription1)
    db.session.commit()
    
    # Create sample SHA claim
    claim1 = ShaClaim(
        patient_id=patient1.patient_id,
        payment_id=billing1.payment_id,
        sha_member_no="SHA123456",
        claim_reference="CLAIM-001",
        coverage_type="FULL",
        amount_claimed=5000.00,
        amount_approved=5000.00,
        claim_status="APPROVED"
    )
    
    db.session.add(claim1)
    db.session.commit()
    
    print("✅ Sample data seeded successfully!")
    print("\n📋 Sample Login Credentials (all passwords: password123):")
    print("  🩺 Doctor: doctor@hospital.com")
    print("  👨‍⚕️ Nurse: nurse@hospital.com")
    print("  💊 Pharmacist: pharmacist@hospital.com")
    print("  💰 Finance: finance@hospital.com")
    print("  📞 Receptionist: receptionist@hospital.com")
