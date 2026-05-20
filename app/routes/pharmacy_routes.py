"""
Pharmacy / Prescriptions Module
GET    /api/pharmacy/          – list prescriptions (filter by patient or staff)
POST   /api/pharmacy/          – issue a prescription (auto-decrements drug stock)
GET    /api/pharmacy/<id>      – get prescription
PUT    /api/pharmacy/<id>      – update prescription
DELETE /api/pharmacy/<id>      – delete prescription
"""

from flask import Blueprint, request
from flask_jwt_extended import jwt_required

from app import db
from app.models import PharmacyPrescription, Patient, DrugInventory, Staff, BillingPayment
from app.utils import success, error, paginate_query

pharmacy_bp = Blueprint("pharmacy", __name__)


@pharmacy_bp.route("/", methods=["GET"])
@jwt_required()
def list_prescriptions():
    page       = request.args.get("page", 1, type=int)
    patient_id = request.args.get("patient_id", type=int)
    staff_id   = request.args.get("staff_id", type=int)

    query = PharmacyPrescription.query
    if patient_id:
        query = query.filter_by(patient_id=patient_id)
    if staff_id:
        query = query.filter_by(staff_id=staff_id)
    return success(paginate_query(query, page))


@pharmacy_bp.route("/", methods=["POST"])
@jwt_required()
def issue_prescription():
    data = request.get_json()
    required = ["patient_id", "drug_id", "staff_id", "dose"]
    missing = [f for f in required if not data.get(f)]
    if missing:
        return error(f"Missing fields: {', '.join(missing)}")

    # Validate references
    if not Patient.query.get(data["patient_id"]):
        return error("Patient not found.", 404)
    if not Staff.query.get(data["staff_id"]):
        return error("Staff not found.", 404)

    drug = DrugInventory.query.get(data["drug_id"])
    if not drug:
        return error("Drug not found in inventory.", 404)

    # Stock check
    quantity_needed = int(data.get("quantity", 1))
    if drug.quantity < quantity_needed:
        return error(
            f"Insufficient stock for '{drug.drug_name}'. "
            f"Available: {drug.quantity}, Requested: {quantity_needed}."
        )

    if data.get("payment_id") and not BillingPayment.query.get(data["payment_id"]):
        return error("Payment record not found.", 404)

    # Deduct stock
    drug.quantity -= quantity_needed

    prescription = PharmacyPrescription(
        patient_id = data["patient_id"],
        drug_id    = data["drug_id"],
        staff_id   = data["staff_id"],
        payment_id = data.get("payment_id"),
        dose       = data["dose"],
    )
    db.session.add(prescription)
    db.session.commit()
    return success(prescription.to_dict(), "Prescription issued. Stock updated.", 201)


@pharmacy_bp.route("/<int:prescription_id>", methods=["GET"])
@jwt_required()
def get_prescription(prescription_id):
    rx = PharmacyPrescription.query.get_or_404(prescription_id)
    return success(rx.to_dict())


@pharmacy_bp.route("/<int:prescription_id>", methods=["PUT"])
@jwt_required()
def update_prescription(prescription_id):
    rx = PharmacyPrescription.query.get_or_404(prescription_id)
    data = request.get_json()
    if "dose" in data:
        rx.dose = data["dose"]
    if "payment_id" in data:
        if data["payment_id"] and not BillingPayment.query.get(data["payment_id"]):
            return error("Payment record not found.", 404)
        rx.payment_id = data["payment_id"]
    db.session.commit()
    return success(rx.to_dict(), "Prescription updated.")


@pharmacy_bp.route("/<int:prescription_id>", methods=["DELETE"])
@jwt_required()
def delete_prescription(prescription_id):
    rx = PharmacyPrescription.query.get_or_404(prescription_id)
    db.session.delete(rx)
    db.session.commit()
    return success(message="Prescription deleted.")
