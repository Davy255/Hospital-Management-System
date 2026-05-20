"""
Receptionist Module
GET    /api/receptionist/patients     – list all patients
POST   /api/receptionist/patients     – register new patient
PUT    /api/receptionist/patients/<id> – update patient info
GET    /api/receptionist/bookings     – list all bookings
POST   /api/receptionist/bookings     – create appointment
PUT    /api/receptionist/bookings/<id> – update appointment
GET    /api/receptionist/check-in/<booking_id> – check in patient for appointment
GET    /api/receptionist/dashboard    – receptionist dashboard stats
"""

from flask import Blueprint, request
from flask_jwt_extended import jwt_required
from datetime import date, datetime

from app import db
from app.models import Patient, Booking, User, Staff
from app.utils import success, error, paginate_query, require_role, get_current_user

receptionist_bp = Blueprint("receptionist", __name__)


@receptionist_bp.route("/patients", methods=["GET"])
@jwt_required()
@require_role("receptionist")
def list_patients():
    """List all patients."""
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
    
    query = query.order_by(Patient.first_name.asc())
    return success(paginate_query(query, page))


@receptionist_bp.route("/patients", methods=["POST"])
@jwt_required()
@require_role("receptionist")
def register_patient():
    """Register a new patient."""
    data = request.get_json()
    required = ["first_name", "last_name"]
    missing = [f for f in required if not data.get(f)]
    if missing:
        return error(f"Missing fields: {', '.join(missing)}")
    
    # Check if patient already exists
    existing = Patient.query.filter(
        db.and_(
            Patient.first_name == data["first_name"],
            Patient.last_name == data["last_name"],
            Patient.contact == data.get("contact")
        )
    ).first()
    
    if existing:
        return error("Patient with these details already exists.", 409)
    
    patient = Patient(
        user_id=data.get("user_id"),
        first_name=data["first_name"],
        last_name=data["last_name"],
        age=data.get("age"),
        gender=data.get("gender"),
        contact=data.get("contact")
    )
    
    db.session.add(patient)
    db.session.commit()
    
    return success(patient.to_dict(), "Patient registered successfully.", 201)


@receptionist_bp.route("/patients/<int:patient_id>", methods=["PUT"])
@jwt_required()
@require_role("receptionist")
def update_patient(patient_id):
    """Update patient information."""
    patient = Patient.query.get_or_404(patient_id)
    data = request.get_json()
    
    updatable_fields = ["first_name", "last_name", "age", "gender", "contact", "user_id"]
    for field in updatable_fields:
        if field in data:
            setattr(patient, field, data[field])
    
    db.session.commit()
    return success(patient.to_dict(), "Patient information updated.")


@receptionist_bp.route("/bookings", methods=["GET"])
@jwt_required()
@require_role("receptionist")
def list_bookings():
    """List all appointments/bookings."""
    page = request.args.get("page", 1, type=int)
    status = request.args.get("status", "").strip()
    date_from = request.args.get("date_from", "").strip()
    patient_id = request.args.get("patient_id", "", type=int)
    
    query = Booking.query
    
    if patient_id:
        query = query.filter_by(patient_id=patient_id)
    if status:
        query = query.filter_by(status=status)
    if date_from:
        try:
            from_date = datetime.strptime(date_from, "%Y-%m-%d").date()
            query = query.filter(Booking.session_date >= from_date)
        except:
            pass
    
    query = query.order_by(Booking.session_date.desc(), Booking.session_time.desc())
    return success(paginate_query(query, page))


@receptionist_bp.route("/bookings", methods=["POST"])
@jwt_required()
@require_role("receptionist")
def create_booking():
    """Create new appointment."""
    data = request.get_json()
    required = ["patient_id", "session_date", "session_time", "service"]
    missing = [f for f in required if not data.get(f)]
    if missing:
        return error(f"Missing fields: {', '.join(missing)}")
    
    # Validate patient exists
    patient = Patient.query.get(data["patient_id"])
    if not patient:
        return error("Patient not found.", 404)
    
    # Validate doctor if provided
    staff_id = data.get("staff_id")
    if staff_id:
        staff = Staff.query.get(staff_id)
        if not staff:
            return error("Staff member not found.", 404)
    
    # Parse date/time
    try:
        session_date = datetime.strptime(data["session_date"], "%Y-%m-%d").date()
        session_time = datetime.strptime(data["session_time"], "%H:%M").time()
    except:
        return error("Invalid date/time format. Use YYYY-MM-DD and HH:MM")
    
    # Check for conflicting bookings
    conflict = Booking.query.filter(
        db.and_(
            Booking.session_date == session_date,
            Booking.session_time == session_time,
            Booking.staff_id == staff_id,
            Booking.status != "CANCELLED"
        )
    ).first()
    
    if conflict:
        return error("Time slot is already booked.", 409)
    
    booking = Booking(
        patient_id=data["patient_id"],
        staff_id=staff_id,
        session_date=session_date,
        session_time=session_time,
        service=data["service"],
        notes=data.get("notes"),
        status="PENDING"
    )
    
    db.session.add(booking)
    db.session.commit()
    
    return success(booking.to_dict(), "Appointment booked successfully.", 201)


@receptionist_bp.route("/bookings/<int:booking_id>", methods=["PUT"])
@jwt_required()
@require_role("receptionist")
def update_booking(booking_id):
    """Update appointment details."""
    booking = Booking.query.get_or_404(booking_id)
    data = request.get_json()
    
    if "session_date" in data:
        try:
            booking.session_date = datetime.strptime(data["session_date"], "%Y-%m-%d").date()
        except:
            return error("Invalid date format. Use YYYY-MM-DD")
    
    if "session_time" in data:
        try:
            booking.session_time = datetime.strptime(data["session_time"], "%H:%M").time()
        except:
            return error("Invalid time format. Use HH:MM")
    
    if "service" in data:
        booking.service = data["service"]
    if "notes" in data:
        booking.notes = data["notes"]
    if "status" in data:
        booking.status = data["status"]
    if "staff_id" in data:
        booking.staff_id = data["staff_id"]
    
    db.session.commit()
    return success(booking.to_dict(), "Appointment updated.")


@receptionist_bp.route("/bookings/<int:booking_id>/check-in", methods=["PUT"])
@jwt_required()
@require_role("receptionist")
def check_in_patient(booking_id):
    """Check in patient for their appointment."""
    booking = Booking.query.get_or_404(booking_id)
    
    if booking.status == "CANCELLED":
        return error("Cannot check in for cancelled appointment.", 400)
    
    booking.status = "CONFIRMED"
    db.session.commit()
    
    return success(booking.to_dict(), "Patient checked in successfully.")


@receptionist_bp.route("/dashboard", methods=["GET"])
@jwt_required()
@require_role("receptionist")
def dashboard():
    """Get receptionist dashboard statistics."""
    today = date.today()
    
    # Today's appointments
    todays_bookings = Booking.query.filter(
        Booking.session_date == today
    ).count()
    
    # Pending appointments
    pending = Booking.query.filter_by(status="PENDING").count()
    
    # Total patients
    total_patients = Patient.query.count()
    
    # New patients this month
    from datetime import datetime
    month_start = date(today.year, today.month, 1)
    new_patients = Patient.query.filter(
        Patient.patient_id.in_(
            db.session.query(Patient.patient_id).filter(
                Patient.patient_id.in_(
                    db.session.query(Patient.patient_id).all()
                )
            )
        )
    ).count()
    
    # Staff members
    staff_count = Staff.query.count()
    
    # Doctors available
    doctors = Staff.query.filter(Staff.role.ilike("%doctor%")).count()
    
    return success({
        "todays_bookings": todays_bookings,
        "pending_appointments": pending,
        "total_patients": total_patients,
        "staff_members": staff_count,
        "doctors_available": doctors,
    })
