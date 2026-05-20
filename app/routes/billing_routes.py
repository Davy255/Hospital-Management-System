"""
Billing / Payments Module
GET    /api/billing/           – list payments (filter by patient, status)
POST   /api/billing/           – create a payment record
GET    /api/billing/<id>       – get single payment
PUT    /api/billing/<id>       – update payment (mark paid, change status)
DELETE /api/billing/<id>       – delete payment record
GET    /api/billing/summary    – revenue summary (total, by method, by status)
"""

from flask import Blueprint, request
from flask_jwt_extended import jwt_required
from datetime import datetime, date
from sqlalchemy import func

from app import db
from app.models import BillingPayment, Patient
from app.utils import success, error, paginate_query

billing_bp = Blueprint("billing", __name__)

VALID_STATUSES  = {"PENDING", "PAID", "PARTIAL", "WAIVED"}
VALID_METHODS   = {"CASH", "MPESA", "BANK", "INSURANCE", "SHA"}


@billing_bp.route("/", methods=["GET"])
@jwt_required()
def list_payments():
    page       = request.args.get("page", 1, type=int)
    patient_id = request.args.get("patient_id", type=int)
    status     = request.args.get("status")

    query = BillingPayment.query
    if patient_id:
        query = query.filter_by(patient_id=patient_id)
    if status:
        query = query.filter(BillingPayment.status.ilike(status))
    query = query.order_by(BillingPayment.payment_date.desc())
    return success(paginate_query(query, page))


@billing_bp.route("/", methods=["POST"])
@jwt_required()
def create_payment():
    data = request.get_json()
    required = ["patient_id", "amount", "payment_method"]
    missing = [f for f in required if data.get(f) is None]
    if missing:
        return error(f"Missing fields: {', '.join(missing)}")

    if not Patient.query.get(data["patient_id"]):
        return error("Patient not found.", 404)

    method = data["payment_method"].upper()
    if method not in VALID_METHODS:
        return error(f"Invalid payment_method. Choose from: {', '.join(VALID_METHODS)}")

    payment_date = date.today()
    if data.get("payment_date"):
        try:
            payment_date = datetime.strptime(data["payment_date"], "%Y-%m-%d").date()
        except ValueError:
            return error("Invalid payment_date format. Use YYYY-MM-DD.")

    payment = BillingPayment(
        patient_id     = data["patient_id"],
        amount         = data["amount"],
        status         = data.get("status", "PENDING").upper(),
        payment_method = method,
        payment_date   = payment_date,
    )
    db.session.add(payment)
    db.session.commit()
    return success(payment.to_dict(), "Payment record created.", 201)


@billing_bp.route("/<int:payment_id>", methods=["GET"])
@jwt_required()
def get_payment(payment_id):
    payment = BillingPayment.query.get_or_404(payment_id)
    return success(payment.to_dict())


@billing_bp.route("/<int:payment_id>", methods=["PUT"])
@jwt_required()
def update_payment(payment_id):
    payment = BillingPayment.query.get_or_404(payment_id)
    data = request.get_json()

    if "amount" in data:
        payment.amount = data["amount"]
    if "status" in data:
        s = data["status"].upper()
        if s not in VALID_STATUSES:
            return error(f"Invalid status. Choose from: {', '.join(VALID_STATUSES)}")
        payment.status = s
    if "payment_method" in data:
        m = data["payment_method"].upper()
        if m not in VALID_METHODS:
            return error(f"Invalid payment_method. Choose from: {', '.join(VALID_METHODS)}")
        payment.payment_method = m
    if "payment_date" in data:
        try:
            payment.payment_date = datetime.strptime(data["payment_date"], "%Y-%m-%d").date()
        except ValueError:
            return error("Invalid date format.")

    db.session.commit()
    return success(payment.to_dict(), "Payment updated.")


@billing_bp.route("/<int:payment_id>", methods=["DELETE"])
@jwt_required()
def delete_payment(payment_id):
    payment = BillingPayment.query.get_or_404(payment_id)
    db.session.delete(payment)
    db.session.commit()
    return success(message="Payment record deleted.")


@billing_bp.route("/summary", methods=["GET"])
@jwt_required()
def revenue_summary():
    total_revenue = db.session.query(
        func.sum(BillingPayment.amount)
    ).filter_by(status="PAID").scalar() or 0

    by_method = db.session.query(
        BillingPayment.payment_method,
        func.sum(BillingPayment.amount).label("total")
    ).filter_by(status="PAID").group_by(BillingPayment.payment_method).all()

    by_status = db.session.query(
        BillingPayment.status,
        func.count(BillingPayment.payment_id).label("count"),
        func.sum(BillingPayment.amount).label("total")
    ).group_by(BillingPayment.status).all()

    return success({
        "total_revenue_paid": float(total_revenue),
        "by_payment_method":  [{"method": r[0], "total": float(r[1])} for r in by_method],
        "by_status":          [{"status": r[0], "count": r[1], "total": float(r[2])} for r in by_status],
    })
