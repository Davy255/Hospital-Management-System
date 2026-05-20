"""
Pharmacy Module (for Pharmacists)
GET    /api/pharmacy/prescriptions      – list pending prescriptions
GET    /api/pharmacy/prescriptions/<id> – view prescription details
PUT    /api/pharmacy/prescriptions/<id> – dispense prescription
GET    /api/pharmacy/inventory          – list drug inventory
POST   /api/pharmacy/inventory          – add new drug to inventory
PUT    /api/pharmacy/inventory/<id>     – update drug inventory
GET    /api/pharmacy/inventory/low-stock – view low stock items
"""

from flask import Blueprint, request
from flask_jwt_extended import jwt_required
from datetime import date

from app import db
from app.models import PharmacyPrescription, DrugInventory, Patient, Booking
from app.utils import success, error, paginate_query, require_role, get_current_user

pharmacy_detailed_bp = Blueprint("pharmacy_detailed", __name__)


@pharmacy_detailed_bp.route("/", methods=["GET"])
@jwt_required()
@require_role("pharmacist")
def pharmacy_root():
    """Root pharmacy endpoint - list pending prescriptions."""
    page = request.args.get("page", 1, type=int)
    status = request.args.get("status", "").strip()
    patient_id = request.args.get("patient_id", "", type=int)
    
    query = PharmacyPrescription.query
    
    if patient_id:
        query = query.filter_by(patient_id=patient_id)
    
    query = query.order_by(PharmacyPrescription.prescription_id.desc())
    
    return success(paginate_query(query, page))


@pharmacy_detailed_bp.route("/prescriptions", methods=["GET"])
@jwt_required()
@require_role("pharmacist")
def list_prescriptions():
    """List all prescriptions (with status filtering)."""
    page = request.args.get("page", 1, type=int)
    status = request.args.get("status", "").strip()
    patient_id = request.args.get("patient_id", "", type=int)
    
    query = PharmacyPrescription.query
    
    if patient_id:
        query = query.filter_by(patient_id=patient_id)
    
    # For now, we'll track dispensed via a flag if added to model
    # This is a simplified approach
    query = query.order_by(PharmacyPrescription.prescription_id.desc())
    
    return success(paginate_query(query, page))


@pharmacy_detailed_bp.route("/prescriptions/<int:prescription_id>", methods=["GET"])
@jwt_required()
@require_role("pharmacist")
def get_prescription(prescription_id):
    """Get prescription details."""
    prescription = PharmacyPrescription.query.get_or_404(prescription_id)
    
    prescription_data = prescription.to_dict()
    if prescription.patient:
        prescription_data["patient"] = prescription.patient.to_dict()
    if prescription.drug:
        prescription_data["drug"] = prescription.drug.to_dict()
    
    return success(prescription_data)


@pharmacy_detailed_bp.route("/prescriptions/<int:prescription_id>/dispense", methods=["PUT"])
@jwt_required()
@require_role("pharmacist")
def dispense_prescription(prescription_id):
    """Mark prescription as dispensed."""
    prescription = PharmacyPrescription.query.get_or_404(prescription_id)
    data = request.get_json()
    
    # Validate drug still available
    if prescription.drug.quantity < 1:
        return error("Drug out of stock. Cannot dispense.", 400)
    
    # Deduct from inventory
    prescription.drug.quantity -= 1
    
    # Update prescription with dispensing info
    prescription.dispensed = True
    prescription.dispensed_date = date.today()
    prescription.dispensed_by = get_current_user().user_id
    
    db.session.commit()
    
    return success(prescription.to_dict(), "Prescription dispensed successfully.")


@pharmacy_detailed_bp.route("/inventory", methods=["GET"])
@jwt_required()
@require_role("pharmacist")
def list_inventory():
    """List all drugs in inventory."""
    page = request.args.get("page", 1, type=int)
    search = request.args.get("search", "").strip()
    
    query = DrugInventory.query
    
    if search:
        like = f"%{search}%"
        query = query.filter(
            db.or_(
                DrugInventory.drug_name.ilike(like),
                DrugInventory.manufacturer.ilike(like)
            )
        )
    
    query = query.order_by(DrugInventory.drug_name.asc())
    return success(paginate_query(query, page))


@pharmacy_detailed_bp.route("/inventory", methods=["POST"])
@jwt_required()
@require_role("pharmacist")
def add_inventory():
    """Add new drug to inventory."""
    data = request.get_json()
    required = ["drug_name", "quantity", "expiry_date"]
    missing = [f for f in required if not data.get(f)]
    if missing:
        return error(f"Missing fields: {', '.join(missing)}")
    
    current_user = get_current_user()
    if not current_user or not current_user.staff_id:
        return error("Staff ID not found.", 401)
    
    drug = DrugInventory(
        staff_id=current_user.staff_id,
        drug_name=data["drug_name"],
        quantity=int(data["quantity"]),
        expiry_date=data["expiry_date"],
        manufacturer=data.get("manufacturer"),
        supplier=data.get("supplier")
    )
    
    db.session.add(drug)
    db.session.commit()
    
    return success(drug.to_dict(), "Drug added to inventory.", 201)


@pharmacy_detailed_bp.route("/inventory/<int:drug_id>", methods=["PUT"])
@jwt_required()
@require_role("pharmacist")
def update_inventory(drug_id):
    """Update drug inventory."""
    drug = DrugInventory.query.get_or_404(drug_id)
    data = request.get_json()
    
    if "quantity" in data:
        drug.quantity = int(data["quantity"])
    if "expiry_date" in data:
        drug.expiry_date = data["expiry_date"]
    if "manufacturer" in data:
        drug.manufacturer = data["manufacturer"]
    if "supplier" in data:
        drug.supplier = data["supplier"]
    if "drug_name" in data:
        drug.drug_name = data["drug_name"]
    
    db.session.commit()
    return success(drug.to_dict(), "Inventory updated.")


@pharmacy_detailed_bp.route("/inventory/low-stock", methods=["GET"])
@jwt_required()
@require_role("pharmacist")
def low_stock_alert():
    """List drugs with low stock (quantity < 10)."""
    threshold = request.args.get("threshold", 10, type=int)
    
    low_stock = DrugInventory.query.filter(
        DrugInventory.quantity < threshold
    ).order_by(DrugInventory.quantity.asc()).all()
    
    return success({
        "threshold": threshold,
        "drugs": [drug.to_dict() for drug in low_stock],
        "count": len(low_stock)
    })


@pharmacy_detailed_bp.route("/inventory/expiring", methods=["GET"])
@jwt_required()
@require_role("pharmacist")
def expiring_drugs():
    """List drugs expiring soon (within 30 days)."""
    from datetime import timedelta
    
    expiry_days = request.args.get("days", 30, type=int)
    today = date.today()
    expiry_threshold = today + timedelta(days=expiry_days)
    
    expiring = DrugInventory.query.filter(
        db.and_(
            DrugInventory.expiry_date > today,
            DrugInventory.expiry_date <= expiry_threshold
        )
    ).order_by(DrugInventory.expiry_date.asc()).all()
    
    return success({
        "threshold_days": expiry_days,
        "drugs": [drug.to_dict() for drug in expiring],
        "count": len(expiring)
    })
