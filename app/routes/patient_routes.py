"""
Patient Module
GET    /api/patients/           – list / search patients
POST   /api/patients/           – register a new patient
GET    /api/patients/<id>       – get patient record
PUT    /api/patients/<id>       – update patient
DELETE /api/patients/<id>       – remove patient
GET    /api/patients/<id>/summary – full patient summary (bookings, labs, billing)
"""

from flask import Blueprint, request
from flask_jwt_extended import jwt_required

from app import db
from app.models import Patient
from app.utils import success, error, paginate_query

patient_bp = Blueprint("patients", __name__)


@patient_bp.route("/", methods=["GET"])
@jwt_required()
def list_patients():
    page = request.args.get("page", 1, type=int)
    search = request.args.get("search", "").strip()
    query = Patient.query
    if search:
        like = f"%{search}%"
        query = query.filter(
            db.or_(
                Patient.first_name.ilike(like),
                Patient.last_name.ilike(like),
                Patient.contact.ilike(like),
            )
        )
    return success(paginate_query(query, page))


@patient_bp.route("/", methods=["POST"])
@jwt_required()
def register_patient():
    data = request.get_json()
    required = ["first_name", "last_name"]
    missing = [f for f in required if not data.get(f)]
    if missing:
        return error(f"Missing fields: {', '.join(missing)}")

    patient = Patient(
        user_id    = data.get("user_id"),
        first_name = data["first_name"],
        last_name  = data["last_name"],
        age        = data.get("age"),
        gender     = data.get("gender"),
        contact    = data.get("contact"),
    )
    db.session.add(patient)
    db.session.commit()
    return success(patient.to_dict(), "Patient registered.", 201)


@patient_bp.route("/<int:patient_id>", methods=["GET"])
@jwt_required()
def get_patient(patient_id):
    patient = Patient.query.get_or_404(patient_id)
    return success(patient.to_dict())


@patient_bp.route("/<int:patient_id>", methods=["PUT"])
@jwt_required()
def update_patient(patient_id):
    patient = Patient.query.get_or_404(patient_id)
    data = request.get_json()
    for field in ["first_name", "last_name", "age", "gender", "contact", "user_id"]:
        if field in data:
            setattr(patient, field, data[field])
    db.session.commit()
    return success(patient.to_dict(), "Patient updated.")


@patient_bp.route("/<int:patient_id>", methods=["DELETE"])
@jwt_required()
def delete_patient(patient_id):
    patient = Patient.query.get_or_404(patient_id)
    db.session.delete(patient)
    db.session.commit()
    return success(message="Patient deleted.")


@patient_bp.route("/<int:patient_id>/summary", methods=["GET"])
@jwt_required()
def patient_summary(patient_id):
    patient = Patient.query.get_or_404(patient_id)
    summary = {
        "patient":       patient.to_dict(),
        "bookings":      [b.to_dict() for b in patient.bookings],
        "lab_reports":   [r.to_dict() for r in patient.lab_reports],
        "billing":       [p.to_dict() for p in patient.billing],
        "prescriptions": [rx.to_dict() for rx in patient.prescriptions],
        "sha_claims":    [c.to_dict() for c in patient.sha_claims],
    }
    return success(summary)
