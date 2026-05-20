"""
Jamii Hospital – SQLAlchemy Models
Mirrors schema.sql exactly. All tables in one file for simplicity.
"""

from app import db
from datetime import date


# ──────────────────────────────────────────────
# Staff
# ──────────────────────────────────────────────
class Staff(db.Model):
    __tablename__ = "staff"

    staff_id   = db.Column(db.Integer, primary_key=True, autoincrement=True)
    first_name = db.Column(db.String(100), nullable=False)
    last_name  = db.Column(db.String(100), nullable=False)
    age        = db.Column(db.Integer, nullable=True)
    gender     = db.Column(db.String(20), nullable=True)
    role       = db.Column(db.String(100), nullable=False)
    email      = db.Column(db.String(150), nullable=False, unique=True)

    # Relationships
    users         = db.relationship("User", back_populates="staff", lazy="dynamic")
    lab_reports   = db.relationship("LabReport", back_populates="staff", lazy="dynamic")
    drug_inventory = db.relationship("DrugInventory", back_populates="staff", lazy="dynamic")
    prescriptions = db.relationship("PharmacyPrescription", back_populates="staff", lazy="dynamic")

    def to_dict(self):
        return {
            "staff_id":   self.staff_id,
            "first_name": self.first_name,
            "last_name":  self.last_name,
            "age":        self.age,
            "gender":     self.gender,
            "role":       self.role,
            "email":      self.email,
        }


# ──────────────────────────────────────────────
# Users (authentication accounts for staff)
# ──────────────────────────────────────────────
class User(db.Model):
    __tablename__ = "users"

    user_id       = db.Column(db.Integer, primary_key=True, autoincrement=True)
    staff_id      = db.Column(db.Integer, db.ForeignKey("staff.staff_id"), nullable=False)
    role          = db.Column(db.String(50), nullable=False, default="receptionist")  # doctor, nurse, pharmacist, finance, receptionist
    department    = db.Column(db.String(100), nullable=True)
    full_name     = db.Column(db.String(150), nullable=False)
    phone_number  = db.Column(db.String(30), nullable=True)
    email         = db.Column(db.String(150), nullable=False, unique=True)
    password_hash = db.Column(db.String(255), nullable=False)

    # Relationships
    staff    = db.relationship("Staff", back_populates="users")
    patients = db.relationship("Patient", back_populates="user", lazy="dynamic")

    def to_dict(self):
        return {
            "user_id":      self.user_id,
            "staff_id":     self.staff_id,
            "role":         self.role,
            "department":   self.department,
            "full_name":    self.full_name,
            "phone_number": self.phone_number,
            "email":        self.email,
        }


# ──────────────────────────────────────────────
# Patients
# ──────────────────────────────────────────────
class Patient(db.Model):
    __tablename__ = "patients"

    patient_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id    = db.Column(db.Integer, db.ForeignKey("users.user_id"), nullable=True)
    first_name = db.Column(db.String(100), nullable=False)
    last_name  = db.Column(db.String(100), nullable=False)
    age        = db.Column(db.Integer, nullable=True)
    gender     = db.Column(db.String(20), nullable=True)
    contact    = db.Column(db.String(50), nullable=True)

    # Relationships
    user          = db.relationship("User", back_populates="patients")
    bookings      = db.relationship("Booking", back_populates="patient", lazy="dynamic")
    lab_reports   = db.relationship("LabReport", back_populates="patient", lazy="dynamic")
    billing       = db.relationship("BillingPayment", back_populates="patient", lazy="dynamic")
    prescriptions = db.relationship("PharmacyPrescription", back_populates="patient", lazy="dynamic")
    sha_claims    = db.relationship("ShaClaim", back_populates="patient", lazy="dynamic")

    def to_dict(self):
        return {
            "patient_id": self.patient_id,
            "user_id":    self.user_id,
            "first_name": self.first_name,
            "last_name":  self.last_name,
            "age":        self.age,
            "gender":     self.gender,
            "contact":    self.contact,
        }


# ──────────────────────────────────────────────
# Bookings
# ──────────────────────────────────────────────
class Booking(db.Model):
    __tablename__ = "bookings"

    session_id   = db.Column(db.Integer, primary_key=True, autoincrement=True)
    patient_id   = db.Column(db.Integer, db.ForeignKey("patients.patient_id"), nullable=False)
    staff_id     = db.Column(db.Integer, db.ForeignKey("staff.staff_id"), nullable=True)
    session_date = db.Column(db.Date, nullable=False)
    session_time = db.Column(db.Time, nullable=False)
    service      = db.Column(db.String(100), nullable=False)
    notes        = db.Column(db.String(500), nullable=True)
    status       = db.Column(db.String(50), nullable=False, default="PENDING")  # PENDING, CONFIRMED, COMPLETED, CANCELLED
    created_at   = db.Column(db.DateTime, nullable=False, default=db.func.current_timestamp())

    patient = db.relationship("Patient", back_populates="bookings")
    staff   = db.relationship("Staff", lazy="joined")

    def to_dict(self):
        return {
            "session_id":   self.session_id,
            "patient_id":   self.patient_id,
            "staff_id":     self.staff_id,
            "session_date": str(self.session_date),
            "session_time": str(self.session_time),
            "service":      self.service,
            "notes":        self.notes,
            "status":       self.status,
            "created_at":   str(self.created_at),
            "staff_name":   f"{self.staff.first_name} {self.staff.last_name}" if self.staff else None,
        }


# ──────────────────────────────────────────────
# Lab Reports
# ──────────────────────────────────────────────
class LabReport(db.Model):
    __tablename__ = "lab_reports"

    lab_report_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    patient_id    = db.Column(db.Integer, db.ForeignKey("patients.patient_id"), nullable=False)
    staff_id      = db.Column(db.Integer, db.ForeignKey("staff.staff_id"), nullable=False)
    report_date   = db.Column(db.Date, nullable=False, default=date.today)
    report_detail = db.Column(db.String(500), nullable=False)

    patient = db.relationship("Patient", back_populates="lab_reports")
    staff   = db.relationship("Staff", back_populates="lab_reports")

    def to_dict(self):
        return {
            "lab_report_id": self.lab_report_id,
            "patient_id":    self.patient_id,
            "staff_id":      self.staff_id,
            "report_date":   str(self.report_date),
            "report_detail": self.report_detail,
        }


# ──────────────────────────────────────────────
# Billing Payments
# ──────────────────────────────────────────────
class BillingPayment(db.Model):
    __tablename__ = "billing_payments"

    payment_id     = db.Column(db.Integer, primary_key=True, autoincrement=True)
    patient_id     = db.Column(db.Integer, db.ForeignKey("patients.patient_id"), nullable=False)
    amount         = db.Column(db.Numeric(12, 2), nullable=False)
    status         = db.Column(db.String(50), nullable=False, default="PENDING")
    payment_method = db.Column(db.String(50), nullable=False)
    payment_date   = db.Column(db.Date, nullable=False, default=date.today)

    patient       = db.relationship("Patient", back_populates="billing")
    prescriptions = db.relationship("PharmacyPrescription", back_populates="payment", lazy="dynamic")
    sha_claims    = db.relationship("ShaClaim", back_populates="payment", lazy="dynamic")

    def to_dict(self):
        return {
            "payment_id":     self.payment_id,
            "patient_id":     self.patient_id,
            "amount":         float(self.amount),
            "status":         self.status,
            "payment_method": self.payment_method,
            "payment_date":   str(self.payment_date),
        }


# ──────────────────────────────────────────────
# Drug Inventory
# ──────────────────────────────────────────────
class DrugInventory(db.Model):
    __tablename__ = "drug_inventory"

    drug_id      = db.Column(db.Integer, primary_key=True, autoincrement=True)
    staff_id     = db.Column(db.Integer, db.ForeignKey("staff.staff_id"), nullable=False)
    drug_name    = db.Column(db.String(150), nullable=False)
    expiry_date  = db.Column(db.Date, nullable=False)
    manufacturer = db.Column(db.String(150), nullable=True)
    supplier     = db.Column(db.String(150), nullable=True)
    quantity     = db.Column(db.Integer, nullable=False)

    staff         = db.relationship("Staff", back_populates="drug_inventory")
    prescriptions = db.relationship("PharmacyPrescription", back_populates="drug", lazy="dynamic")

    def to_dict(self):
        return {
            "drug_id":      self.drug_id,
            "staff_id":     self.staff_id,
            "drug_name":    self.drug_name,
            "expiry_date":  str(self.expiry_date),
            "manufacturer": self.manufacturer,
            "supplier":     self.supplier,
            "quantity":     self.quantity,
        }


# ──────────────────────────────────────────────
# Pharmacy Prescriptions
# ──────────────────────────────────────────────
class PharmacyPrescription(db.Model):
    __tablename__ = "pharmacy_prescriptions"

    prescription_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    patient_id      = db.Column(db.Integer, db.ForeignKey("patients.patient_id"), nullable=False)
    drug_id         = db.Column(db.Integer, db.ForeignKey("drug_inventory.drug_id"), nullable=False)
    staff_id        = db.Column(db.Integer, db.ForeignKey("staff.staff_id"), nullable=False)
    payment_id      = db.Column(db.Integer, db.ForeignKey("billing_payments.payment_id"), nullable=True)
    dose            = db.Column(db.String(100), nullable=False)

    patient = db.relationship("Patient", back_populates="prescriptions")
    drug    = db.relationship("DrugInventory", back_populates="prescriptions")
    staff   = db.relationship("Staff", back_populates="prescriptions")
    payment = db.relationship("BillingPayment", back_populates="prescriptions")

    def to_dict(self):
        return {
            "prescription_id": self.prescription_id,
            "patient_id":      self.patient_id,
            "drug_id":         self.drug_id,
            "staff_id":        self.staff_id,
            "payment_id":      self.payment_id,
            "dose":            self.dose,
            "drug_name":       self.drug.drug_name if self.drug else None,
        }


# ──────────────────────────────────────────────
# SHA Claims
# ──────────────────────────────────────────────
class ShaClaim(db.Model):
    __tablename__ = "sha_claims"

    claim_id         = db.Column(db.Integer, primary_key=True, autoincrement=True)
    patient_id       = db.Column(db.Integer, db.ForeignKey("patients.patient_id"), nullable=False)
    payment_id       = db.Column(db.Integer, db.ForeignKey("billing_payments.payment_id"), nullable=False)
    sha_member_no    = db.Column(db.String(50), nullable=False)
    claim_reference  = db.Column(db.String(100), nullable=False, unique=True)
    coverage_type    = db.Column(db.String(20), nullable=False)  # FULL | PARTIAL
    amount_claimed   = db.Column(db.Numeric(12, 2), nullable=False)
    amount_approved  = db.Column(db.Numeric(12, 2), nullable=True)
    claim_status     = db.Column(db.String(50), nullable=False, default="SUBMITTED")
    claim_date       = db.Column(db.Date, nullable=False, default=date.today)
    processed_date   = db.Column(db.Date, nullable=True)

    patient = db.relationship("Patient", back_populates="sha_claims")
    payment = db.relationship("BillingPayment", back_populates="sha_claims")

    def to_dict(self):
        return {
            "claim_id":        self.claim_id,
            "patient_id":      self.patient_id,
            "payment_id":      self.payment_id,
            "sha_member_no":   self.sha_member_no,
            "claim_reference": self.claim_reference,
            "coverage_type":   self.coverage_type,
            "amount_claimed":  float(self.amount_claimed),
            "amount_approved": float(self.amount_approved) if self.amount_approved else None,
            "claim_status":    self.claim_status,
            "claim_date":      str(self.claim_date),
            "processed_date":  str(self.processed_date) if self.processed_date else None,
        }
