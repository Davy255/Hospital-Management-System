"""
Database initialization script
Run this once to create all tables
"""
from app import create_app, db
from app.models import Staff, User, Patient, Booking, LabReport, BillingPayment, DrugInventory, PharmacyPrescription, ShaClaim

app = create_app()

with app.app_context():
    # Create all tables
    db.create_all()
    print("✅ Database tables created successfully!")
    print("\nTables created:")
    print("  - staff")
    print("  - users")
    print("  - patients")
    print("  - bookings")
    print("  - lab_reports")
    print("  - billing_payments")
    print("  - drug_inventory")
    print("  - pharmacy_prescriptions")
    print("  - sha_claims")
