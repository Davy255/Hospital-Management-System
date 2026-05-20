"""
Booking/Appointments Module
GET    /api/bookings/           – list bookings (receptionist, doctor, patient can view)
POST   /api/bookings/           – create new booking (receptionist)
GET    /api/bookings/<id>       – get booking details
PUT    /api/bookings/<id>       – update booking (receptionist, doctor)
DELETE /api/bookings/<id>       – cancel booking (receptionist)
GET    /api/bookings/patient/<patient_id> – get patient's bookings
GET    /api/bookings/availability – check available slots
"""

from flask import Blueprint, request
from flask_jwt_extended import jwt_required
from datetime import datetime, timedelta

from app import db
from app.models import Booking, Patient, Staff, User
from app.utils import success, error, paginate_query, require_role, get_current_user

booking_bp = Blueprint("bookings", __name__)


@booking_bp.route("/", methods=["GET"])
@jwt_required()
def list_bookings():
    """List all bookings (with filtering by date, status, patient)."""
    page = request.args.get("page", 1, type=int)
    status = request.args.get("status", "").strip()
    patient_id = request.args.get("patient_id", "", type=int)
    date_from = request.args.get("date_from", "").strip()
    
    query = Booking.query
    
    if patient_id:
        query = query.filter_by(patient_id=patient_id)
    if status:
        query = query.filter_by(status=status)
    if date_from:
        try:
            date_obj = datetime.strptime(date_from, "%Y-%m-%d").date()
            query = query.filter(Booking.session_date >= date_obj)
        except:
            pass
    
    query = query.order_by(Booking.session_date.desc(), Booking.session_time.desc())
    return success(paginate_query(query, page))


@booking_bp.route("/", methods=["POST"])
@jwt_required()
@require_role("receptionist", "doctor")
def create_booking():
    """Create a new appointment booking."""
    data = request.get_json()
    required = ["patient_id", "session_date", "session_time", "service"]
    missing = [f for f in required if not data.get(f)]
    if missing:
        return error(f"Missing fields: {', '.join(missing)}")
    
    # Validate patient exists
    patient = Patient.query.get(data["patient_id"])
    if not patient:
        return error("Patient not found.", 404)
    
    # Validate staff if provided
    staff_id = data.get("staff_id")
    if staff_id:
        staff = Staff.query.get(staff_id)
        if not staff:
            return error("Staff not found.", 404)
    
    # Validate date/time format
    try:
        session_date = datetime.strptime(data["session_date"], "%Y-%m-%d").date()
        session_time = datetime.strptime(data["session_time"], "%H:%M").time()
    except:
        return error("Invalid date/time format. Use YYYY-MM-DD and HH:MM")
    
    booking = Booking(
        patient_id=data["patient_id"],
        staff_id=staff_id,
        session_date=session_date,
        session_time=session_time,
        service=data["service"],
        notes=data.get("notes"),
        status=data.get("status", "PENDING")
    )
    
    db.session.add(booking)
    db.session.commit()
    
    return success(booking.to_dict(), "Booking created successfully.", 201)


@booking_bp.route("/<int:booking_id>", methods=["GET"])
@jwt_required()
def get_booking(booking_id):
    """Get booking details."""
    booking = Booking.query.get_or_404(booking_id)
    return success(booking.to_dict())


@booking_bp.route("/<int:booking_id>", methods=["PUT"])
@jwt_required()
@require_role("receptionist", "doctor")
def update_booking(booking_id):
    """Update a booking."""
    booking = Booking.query.get_or_404(booking_id)
    data = request.get_json()
    
    # Update allowed fields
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
    return success(booking.to_dict(), "Booking updated.")


@booking_bp.route("/<int:booking_id>", methods=["DELETE"])
@jwt_required()
@require_role("receptionist", "doctor")
def cancel_booking(booking_id):
    """Cancel a booking."""
    booking = Booking.query.get_or_404(booking_id)
    booking.status = "CANCELLED"
    db.session.commit()
    return success(message="Booking cancelled.")


@booking_bp.route("/patient/<int:patient_id>", methods=["GET"])
@jwt_required()
def get_patient_bookings(patient_id):
    """Get all bookings for a specific patient."""
    Patient.query.get_or_404(patient_id)  # Validate patient exists
    page = request.args.get("page", 1, type=int)
    query = Booking.query.filter_by(patient_id=patient_id).order_by(Booking.session_date.desc())
    return success(paginate_query(query, page))


@booking_bp.route("/availability", methods=["GET"])
@jwt_required()
def check_availability():
    """Check available appointment slots for a date."""
    date_str = request.args.get("date")
    if not date_str:
        return error("Date parameter required (YYYY-MM-DD)")
    
    try:
        check_date = datetime.strptime(date_str, "%Y-%m-%d").date()
    except:
        return error("Invalid date format. Use YYYY-MM-DD")
    
    # Define available slots (9 AM to 5 PM, 30-min intervals)
    available_slots = []
    start_hour = 9
    end_hour = 17
    
    for hour in range(start_hour, end_hour):
        for minute in [0, 30]:
            slot_time = f"{hour:02d}:{minute:02d}"
            # Check if slot is booked
            booked = Booking.query.filter(
                Booking.session_date == check_date,
                Booking.session_time == datetime.strptime(slot_time, "%H:%M").time(),
                Booking.status != "CANCELLED"
            ).first()
            
            available_slots.append({
                "time": slot_time,
                "available": booked is None
            })
    
    return success({
        "date": str(check_date),
        "slots": available_slots
    })
