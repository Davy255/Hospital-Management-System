"""
Insurance / SHA Claims Module
GET    /api/sha/               – list claims (filter by patient, status)
POST   /api/sha/               – submit a new SHA claim
GET    /api/sha/<id>           – get claim
PUT    /api/sha/<id>           – update claim (approve, reject, process)
DELETE /api/sha/<id>           – delete claim
"""

import uuid
from flask import Blueprint, request
from flask_jwt_extended import jwt_required
from datetime import datetime, date

from app import db
from app.models import ShaClaim, Patient, BillingPayment
from app.utils import success, error, paginate_query

sha_bp = Blueprint("sha", __name__)

VALID_STATUSES   = {"SUBMITTED", "UNDER_REVIEW", "APPROVED", "REJECTED", "PAID"}
VALID_COVERAGE   = {"FULL", "PARTIAL"}


@sha_bp.route("/", methods=["GET"])
@jwt_required()
def list_claims():
    page       = request.args.get("page", 1, type=int)
    patient_id = request.args.get("patient_id", type=int)
    status     = request.args.get("status")

    query = ShaClaim.query
    if patient_id:
        query = query.filter_by(patient_id=patient_id)
    if status:
        query = query.filter(ShaClaim.claim_status.ilike(status))
    query = query.order_by(ShaClaim.claim_date.desc())
    return success(paginate_query(query, page))


@sha_bp.route("/", methods=["POST"])
@jwt_required()
def submit_claim():
    data = request.get_json()
    required = ["patient_id", "payment_id", "sha_member_no", "coverage_type", "amount_claimed"]
    missing = [f for f in required if data.get(f) is None]
    if missing:
        return error(f"Missing fields: {', '.join(missing)}")

    if not Patient.query.get(data["patient_id"]):
        return error("Patient not found.", 404)
    if not BillingPayment.query.get(data["payment_id"]):
        return error("Payment record not found.", 404)

    coverage = data["coverage_type"].upper()
    if coverage not in VALID_COVERAGE:
        return error(f"coverage_type must be FULL or PARTIAL.")

    # Auto-generate a unique claim reference
    ref = data.get("claim_reference") or f"SHA-{uuid.uuid4().hex[:10].upper()}"

    claim_date = date.today()
    if data.get("claim_date"):
        try:
            claim_date = datetime.strptime(data["claim_date"], "%Y-%m-%d").date()
        except ValueError:
            return error("Invalid claim_date format. Use YYYY-MM-DD.")

    claim = ShaClaim(
        patient_id      = data["patient_id"],
        payment_id      = data["payment_id"],
        sha_member_no   = data["sha_member_no"],
        claim_reference = ref,
        coverage_type   = coverage,
        amount_claimed  = data["amount_claimed"],
        amount_approved = data.get("amount_approved"),
        claim_status    = data.get("claim_status", "SUBMITTED").upper(),
        claim_date      = claim_date,
    )
    db.session.add(claim)
    db.session.commit()
    return success(claim.to_dict(), "SHA claim submitted.", 201)


@sha_bp.route("/<int:claim_id>", methods=["GET"])
@jwt_required()
def get_claim(claim_id):
    claim = ShaClaim.query.get_or_404(claim_id)
    return success(claim.to_dict())


@sha_bp.route("/<int:claim_id>", methods=["PUT"])
@jwt_required()
def update_claim(claim_id):
    claim = ShaClaim.query.get_or_404(claim_id)
    data = request.get_json()

    if "claim_status" in data:
        s = data["claim_status"].upper()
        if s not in VALID_STATUSES:
            return error(f"Invalid status. Choose from: {', '.join(VALID_STATUSES)}")
        claim.claim_status = s
    if "amount_approved" in data:
        claim.amount_approved = data["amount_approved"]
    if "coverage_type" in data:
        c = data["coverage_type"].upper()
        if c not in VALID_COVERAGE:
            return error("coverage_type must be FULL or PARTIAL.")
        claim.coverage_type = c
    if "processed_date" in data:
        try:
            claim.processed_date = datetime.strptime(data["processed_date"], "%Y-%m-%d").date()
        except ValueError:
            return error("Invalid processed_date format.")

    db.session.commit()
    return success(claim.to_dict(), "SHA claim updated.")


@sha_bp.route("/<int:claim_id>", methods=["DELETE"])
@jwt_required()
def delete_claim(claim_id):
    claim = ShaClaim.query.get_or_404(claim_id)
    db.session.delete(claim)
    db.session.commit()
    return success(message="SHA claim deleted.")
