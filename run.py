"""
Jamii Hospital Management System – Flask Entry Point

Run locally:
    python run.py

Or with Flask CLI:
    flask --app run run --debug
"""

from app import create_app, db
from app.models import (  # noqa – ensures models are registered with SQLAlchemy
    Staff, User, Patient, Booking,
    LabReport, BillingPayment, DrugInventory,
    PharmacyPrescription, ShaClaim,
)

app = create_app()


@app.shell_context_processor
def make_shell_context():
    """Expose models in `flask shell` for quick testing."""
    return {
        "db": db,
        "Staff": Staff,
        "User": User,
        "Patient": Patient,
        "Booking": Booking,
        "LabReport": LabReport,
        "BillingPayment": BillingPayment,
        "DrugInventory": DrugInventory,
        "PharmacyPrescription": PharmacyPrescription,
        "ShaClaim": ShaClaim,
    }


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
