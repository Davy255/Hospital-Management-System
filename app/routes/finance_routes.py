"""
Finance Module (for Finance/Billing Staff)
GET    /api/finance/payments          – list all payments
GET    /api/finance/payments/<id>     – payment details
POST   /api/finance/payments          – record new payment
PUT    /api/finance/payments/<id>     – update payment
DELETE /api/finance/payments/<id>     – delete payment (void)
GET    /api/finance/summary           – revenue summary & statistics
GET    /api/finance/patients/debt     – list patients with pending payments
GET    /api/finance/reports/daily     – daily revenue report
GET    /api/finance/reports/monthly   – monthly revenue report
"""

from flask import Blueprint, request
from flask_jwt_extended import jwt_required
from datetime import date, timedelta
from decimal import Decimal

from app import db
from app.models import BillingPayment, Patient, ShaClaim
from app.utils import success, error, paginate_query, require_role, get_current_user

finance_bp = Blueprint("finance", __name__)


@finance_bp.route("/payments", methods=["GET"])
@jwt_required()
@require_role("finance")
def list_payments():
    """List all payments with filtering."""
    page = request.args.get("page", 1, type=int)
    status = request.args.get("status", "").strip()
    patient_id = request.args.get("patient_id", "", type=int)
    date_from = request.args.get("date_from", "").strip()
    date_to = request.args.get("date_to", "").strip()
    
    query = BillingPayment.query
    
    if patient_id:
        query = query.filter_by(patient_id=patient_id)
    if status:
        query = query.filter_by(status=status)
    
    if date_from:
        try:
            from_date = date.fromisoformat(date_from)
            query = query.filter(BillingPayment.payment_date >= from_date)
        except:
            pass
    
    if date_to:
        try:
            to_date = date.fromisoformat(date_to)
            query = query.filter(BillingPayment.payment_date <= to_date)
        except:
            pass
    
    query = query.order_by(BillingPayment.payment_date.desc())
    return success(paginate_query(query, page))


@finance_bp.route("/payments/<int:payment_id>", methods=["GET"])
@jwt_required()
@require_role("finance")
def get_payment(payment_id):
    """Get payment details."""
    payment = BillingPayment.query.get_or_404(payment_id)
    
    payment_data = payment.to_dict()
    if payment.patient:
        payment_data["patient"] = payment.patient.to_dict()
    
    return success(payment_data)


@finance_bp.route("/payments", methods=["POST"])
@jwt_required()
@require_role("finance")
def create_payment():
    """Record a new payment."""
    data = request.get_json()
    required = ["patient_id", "amount", "payment_method"]
    missing = [f for f in required if not data.get(f)]
    if missing:
        return error(f"Missing fields: {', '.join(missing)}")
    
    # Validate patient exists
    patient = Patient.query.get(data["patient_id"])
    if not patient:
        return error("Patient not found.", 404)
    
    payment = BillingPayment(
        patient_id=data["patient_id"],
        amount=Decimal(str(data["amount"])),
        payment_method=data["payment_method"],
        status=data.get("status", "COMPLETED"),
        payment_date=date.today()
    )
    
    db.session.add(payment)
    db.session.commit()
    
    return success(payment.to_dict(), "Payment recorded successfully.", 201)


@finance_bp.route("/payments/<int:payment_id>", methods=["PUT"])
@jwt_required()
@require_role("finance")
def update_payment(payment_id):
    """Update a payment record."""
    payment = BillingPayment.query.get_or_404(payment_id)
    data = request.get_json()
    
    if "amount" in data:
        payment.amount = Decimal(str(data["amount"]))
    if "status" in data:
        payment.status = data["status"]
    if "payment_method" in data:
        payment.payment_method = data["payment_method"]
    
    db.session.commit()
    return success(payment.to_dict(), "Payment updated.")


@finance_bp.route("/payments/<int:payment_id>", methods=["DELETE"])
@jwt_required()
@require_role("finance")
def void_payment(payment_id):
    """Void/cancel a payment."""
    payment = BillingPayment.query.get_or_404(payment_id)
    payment.status = "VOID"
    db.session.commit()
    
    return success(message="Payment voided.")


@finance_bp.route("/summary", methods=["GET"])
@jwt_required()
@require_role("finance")
def revenue_summary():
    """Get revenue summary and key statistics."""
    # Total revenue
    total_payments = db.session.query(db.func.sum(BillingPayment.amount)).filter(
        BillingPayment.status == "COMPLETED"
    ).scalar() or 0
    
    # Pending payments
    pending_amount = db.session.query(db.func.sum(BillingPayment.amount)).filter(
        BillingPayment.status == "PENDING"
    ).scalar() or 0
    
    # Count of payments
    payment_count = BillingPayment.query.filter_by(status="COMPLETED").count()
    
    # Average payment
    avg_payment = float(total_payments) / payment_count if payment_count > 0 else 0
    
    # Insurance claims stats
    approved_claims = db.session.query(db.func.sum(ShaClaim.amount_approved)).filter(
        ShaClaim.claim_status == "APPROVED"
    ).scalar() or 0
    
    return success({
        "total_revenue": float(total_payments),
        "pending_amount": float(pending_amount),
        "payment_count": payment_count,
        "average_payment": avg_payment,
        "approved_insurance_claims": float(approved_claims),
    })


@finance_bp.route("/patients/debt", methods=["GET"])
@jwt_required()
@require_role("finance")
def patients_with_debt():
    """List patients with pending/unpaid bills."""
    page = request.args.get("page", 1, type=int)
    
    # Get patients with pending payments
    pending_payments = db.session.query(
        BillingPayment.patient_id,
        db.func.sum(BillingPayment.amount).label("total_debt")
    ).filter(
        BillingPayment.status == "PENDING"
    ).group_by(BillingPayment.patient_id).all()
    
    patient_ids = [p[0] for p in pending_payments]
    debt_map = {p[0]: float(p[1]) for p in pending_payments}
    
    query = Patient.query.filter(Patient.patient_id.in_(patient_ids))
    paginated = query.paginate(page=page, per_page=10, error_out=False)
    
    data = []
    for patient in paginated.items:
        patient_data = patient.to_dict()
        patient_data["pending_amount"] = debt_map.get(patient.patient_id, 0)
        data.append(patient_data)
    
    return success({
        "data": data,
        "total": paginated.total,
        "pages": paginated.pages,
        "current_page": page,
        "per_page": 10,
    })


@finance_bp.route("/reports/daily", methods=["GET"])
@jwt_required()
@require_role("finance")
def daily_report():
    """Get daily revenue report."""
    report_date = request.args.get("date", str(date.today()))
    
    try:
        report_date = date.fromisoformat(report_date)
    except:
        return error("Invalid date format. Use YYYY-MM-DD")
    
    payments = BillingPayment.query.filter(
        db.and_(
            BillingPayment.payment_date == report_date,
            BillingPayment.status == "COMPLETED"
        )
    ).all()
    
    total_revenue = sum(float(p.amount) for p in payments)
    
    return success({
        "date": str(report_date),
        "payments": [p.to_dict() for p in payments],
        "total_revenue": total_revenue,
        "payment_count": len(payments),
    })


@finance_bp.route("/reports/monthly", methods=["GET"])
@jwt_required()
@require_role("finance")
def monthly_report():
    """Get monthly revenue report."""
    year = request.args.get("year", date.today().year, type=int)
    month = request.args.get("month", date.today().month, type=int)
    
    # Calculate start and end of month
    first_day = date(year, month, 1)
    if month == 12:
        last_day = date(year + 1, 1, 1) - timedelta(days=1)
    else:
        last_day = date(year, month + 1, 1) - timedelta(days=1)
    
    payments = BillingPayment.query.filter(
        db.and_(
            BillingPayment.payment_date >= first_day,
            BillingPayment.payment_date <= last_day,
            BillingPayment.status == "COMPLETED"
        )
    ).all()
    
    # Group by day
    daily_summary = {}
    for payment in payments:
        day = str(payment.payment_date)
        if day not in daily_summary:
            daily_summary[day] = {"count": 0, "amount": 0}
        daily_summary[day]["count"] += 1
        daily_summary[day]["amount"] += float(payment.amount)
    
    total_revenue = sum(float(p.amount) for p in payments)
    
    return success({
        "period": f"{year}-{month:02d}",
        "daily_summary": daily_summary,
        "total_revenue": total_revenue,
        "total_transactions": len(payments),
        "average_transaction": total_revenue / len(payments) if payments else 0,
    })
