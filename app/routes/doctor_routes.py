"""
Doctor Module
GET    /api/doctor/patients      – list patients (all or assigned)
GET    /api/doctor/patients/<id> – view detailed patient medical history
POST   /api/doctor/lab-reports   – create lab report
GET    /api/doctor/lab-reports   – list lab reports
PUT    /api/doctor/lab-reports/<id> – update lab report
POST   /api/doctor/prescriptions – create prescription
GET    /api/doctor/prescriptions – list prescriptions issued by doctor
GET    /api/doctor/bookings      – view doctor's appointment schedule
PUT    /api/doctor/bookings/<id> – mark booking as completed
"""

from flask import Blueprint, request
from flask_jwt_extended import jwt_required
from datetime import date

from app import db
from app.models import Patient, LabReport, PharmacyPrescription, Booking, DrugInventory, Staff, User
from app.utils import success, error, paginate_query, require_role, get_current_user

doctor_bp = Blueprint("doctor", __name__)


@doctor_bp.route("/patients", methods=["GET"])
@jwt_required()
@require_role("doctor")
def list_patients():
    """List all patients for doctor."""
    page = request.args.get("page", 1, type=int)
    search = request.args.get("search", "").strip()
    
    query = Patient.query
    if search:
        like = f"%{search}%"
        query = query.filter(
            db.or_(
                Patient.first_name.ilike(like),
                Patient.last_name.ilike(like),
                Patient.contact.ilike(like)
            )
        )
    
    return success(paginate_query(query, page))


@doctor_bp.route("/patients/<int:patient_id>", methods=["GET"])
@jwt_required()
@require_role("doctor")
def get_patient_medical_history(patient_id):
    """Get detailed medical history for a patient."""
    patient = Patient.query.get_or_404(patient_id)
    
    medical_history = {
        "patient": patient.to_dict(),
        "lab_reports": [r.to_dict() for r in patient.lab_reports],
        "prescriptions": [p.to_dict() for p in patient.prescriptions],
        "bookings": [b.to_dict() for b in patient.bookings],
        "billing": [bill.to_dict() for bill in patient.billing],
    }
    
    return success(medical_history)


@doctor_bp.route("/lab-reports", methods=["POST"])
@jwt_required()
@require_role("doctor")
def create_lab_report():
    """Create a new lab report for a patient."""
    data = request.get_json()
    required = ["patient_id", "report_detail"]
    missing = [f for f in required if not data.get(f)]
    if missing:
        return error(f"Missing fields: {', '.join(missing)}")
    
    # Get current user (doctor)
    current_user = get_current_user()
    if not current_user or not current_user.staff_id:
        return error("Doctor staff ID not found.", 401)
    
    # Validate patient exists
    patient = Patient.query.get(data["patient_id"])
    if not patient:
        return error("Patient not found.", 404)
    
    lab_report = LabReport(
        patient_id=data["patient_id"],
        staff_id=current_user.staff_id,
        report_date=date.today(),
        report_detail=data["report_detail"]
    )
    
    db.session.add(lab_report)
    db.session.commit()
    
    return success(lab_report.to_dict(), "Lab report created.", 201)


@doctor_bp.route("/lab-reports", methods=["GET"])
@jwt_required()
@require_role("doctor")
def list_lab_reports():
    """List all lab reports created by this doctor."""
    current_user = get_current_user()
    page = request.args.get("page", 1, type=int)
    patient_id = request.args.get("patient_id", "", type=int)
    
    query = LabReport.query.filter_by(staff_id=current_user.staff_id)
    if patient_id:
        query = query.filter_by(patient_id=patient_id)
    
    query = query.order_by(LabReport.report_date.desc())
    return success(paginate_query(query, page))


@doctor_bp.route("/lab-reports/<int:report_id>", methods=["PUT"])
@jwt_required()
@require_role("doctor")
def update_lab_report(report_id):
    """Update a lab report."""
    report = LabReport.query.get_or_404(report_id)
    
    # Ensure doctor owns this report
    current_user = get_current_user()
    if report.staff_id != current_user.staff_id:
        return error("You can only update your own reports.", 403)
    
    data = request.get_json()
    if "report_detail" in data:
        report.report_detail = data["report_detail"]
    
    db.session.commit()
    return success(report.to_dict(), "Lab report updated.")


@doctor_bp.route("/prescriptions", methods=["POST"])
@jwt_required()
@require_role("doctor")
def create_prescription():
    """Create a prescription for a patient."""
    data = request.get_json()
    required = ["patient_id", "drug_id", "dose"]
    missing = [f for f in required if not data.get(f)]
    if missing:
        return error(f"Missing fields: {', '.join(missing)}")
    
    current_user = get_current_user()
    if not current_user or not current_user.staff_id:
        return error("Doctor staff ID not found.", 401)
    
    # Validate patient and drug exist
    patient = Patient.query.get(data["patient_id"])
    drug = DrugInventory.query.get(data["drug_id"])
    
    if not patient:
        return error("Patient not found.", 404)
    if not drug:
        return error("Drug not found.", 404)
    if drug.quantity <= 0:
        return error("Drug out of stock.", 400)
    
    prescription = PharmacyPrescription(
        patient_id=data["patient_id"],
        drug_id=data["drug_id"],
        staff_id=current_user.staff_id,
        payment_id=data.get("payment_id"),
        dose=data["dose"]
    )
    
    # Deduct from inventory
    drug.quantity -= 1
    
    db.session.add(prescription)
    db.session.commit()
    
    return success(prescription.to_dict(), "Prescription created.", 201)


@doctor_bp.route("/prescriptions", methods=["GET"])
@jwt_required()
@require_role("doctor")
def list_prescriptions():
    """List prescriptions issued by this doctor."""
    current_user = get_current_user()
    page = request.args.get("page", 1, type=int)
    patient_id = request.args.get("patient_id", "", type=int)
    
    query = PharmacyPrescription.query.filter_by(staff_id=current_user.staff_id)
    if patient_id:
        query = query.filter_by(patient_id=patient_id)
    
    return success(paginate_query(query, page))


@doctor_bp.route("/bookings", methods=["GET"])
@jwt_required()
@require_role("doctor")
def get_doctor_schedule():
    """Get doctor's appointment schedule."""
    current_user = get_current_user()
    page = request.args.get("page", 1, type=int)
    status = request.args.get("status", "").strip()
    
    query = Booking.query.filter_by(staff_id=current_user.staff_id)
    if status:
        query = query.filter_by(status=status)
    
    query = query.order_by(Booking.session_date.asc(), Booking.session_time.asc())
    return success(paginate_query(query, page))


@doctor_bp.route("/bookings/<int:booking_id>/complete", methods=["PUT"])
@jwt_required()
@require_role("doctor")
def complete_booking(booking_id):
    """Mark a booking as completed."""
    booking = Booking.query.get_or_404(booking_id)
    
    # Ensure doctor is assigned to this booking
    current_user = get_current_user()
    if booking.staff_id != current_user.staff_id:
        return error("You are not assigned to this booking.", 403)
    
    booking.status = "COMPLETED"
    db.session.commit()
    
    return success(booking.to_dict(), "Booking marked as completed.")
