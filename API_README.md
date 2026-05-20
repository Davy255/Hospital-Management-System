# Jamii Hospital Management System – Backend API

A complete Flask + MySQL REST API for the Jamii Hospital Management System.  
Covers all 9 hospital modules with JWT authentication.

---

## Tech Stack

| Layer      | Technology                      |
|------------|---------------------------------|
| Framework  | Flask 3.0                       |
| Database   | MySQL (via PyMySQL + SQLAlchemy) |
| Auth       | JWT (Flask-JWT-Extended)        |
| Passwords  | Bcrypt                          |
| Migrations | Flask-Migrate (Alembic)         |

---

## Project Structure

```
jamii_hospital/
├── run.py                  # App entry point
├── seed.py                 # Demo data loader
├── requirements.txt
├── .env.example
├── config/
│   └── config.py
├── app/
│   ├── __init__.py         # App factory + blueprint registration
│   ├── utils.py            # Shared helpers (success/error/paginate)
│   ├── models/
│   │   └── models.py       # All 9 SQLAlchemy models
│   └── routes/
│       ├── auth_routes.py
│       ├── staff_routes.py
│       ├── patient_routes.py
│       ├── booking_routes.py
│       ├── lab_routes.py
│       ├── billing_routes.py
│       ├── inventory_routes.py
│       ├── pharmacy_routes.py
│       └── sha_routes.py
```

---

## Setup & Run

### 1. Clone and install dependencies

```bash
cd jamii_hospital
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure environment

```bash
cp .env.example .env
# Edit .env and fill in your MySQL credentials
```

### 3. Create the database in MySQL

```sql
CREATE DATABASE jamii_hospital_ms CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 4. Run migrations (creates all tables)

```bash
flask --app run db init       # Only first time
flask --app run db migrate -m "initial"
flask --app run db upgrade
```

**Or** use the existing `schema.sql` directly:

```bash
mysql -u root -p jamii_hospital_ms < schema.sql
```

### 5. Seed demo data

```bash
python seed.py
```

### 6. Start the server

```bash
python run.py
# Server runs at http://localhost:5000
```

---

## Authentication

All endpoints (except login/register) require a **Bearer token** in the `Authorization` header:

```
Authorization: Bearer <access_token>
```

Get a token by calling `POST /api/auth/login`.

---

## API Endpoints

### Health Check
| Method | URL           | Description        |
|--------|---------------|--------------------|
| GET    | /api/health   | System status ping |

---

### Auth (`/api/auth`)
| Method | URL                  | Auth | Description                    |
|--------|----------------------|------|--------------------------------|
| POST   | /api/auth/register   | No   | Create user account for staff  |
| POST   | /api/auth/login      | No   | Login → returns JWT token      |
| GET    | /api/auth/me         | Yes  | Get current user info          |

**Login request:**
```json
{ "email": "amina@jamii.co.ke", "password": "jamii2024" }
```

---

### Staff (`/api/staff`)
| Method | URL                 | Description           |
|--------|---------------------|-----------------------|
| GET    | /api/staff/         | List staff (paginated, filter ?role=Doctor) |
| POST   | /api/staff/         | Create staff record   |
| GET    | /api/staff/<id>     | Get staff member      |
| PUT    | /api/staff/<id>     | Update staff          |
| DELETE | /api/staff/<id>     | Delete staff          |

---

### Patients (`/api/patients`)
| Method | URL                          | Description                  |
|--------|------------------------------|------------------------------|
| GET    | /api/patients/               | List/search patients (?search=) |
| POST   | /api/patients/               | Register patient             |
| GET    | /api/patients/<id>           | Get patient                  |
| PUT    | /api/patients/<id>           | Update patient               |
| DELETE | /api/patients/<id>           | Delete patient               |
| GET    | /api/patients/<id>/summary   | Full patient summary (all linked records) |

---

### Bookings (`/api/bookings`)
| Method | URL                    | Description                                    |
|--------|------------------------|------------------------------------------------|
| GET    | /api/bookings/         | List bookings (?patient_id, ?status, ?date)    |
| POST   | /api/bookings/         | Create booking                                 |
| GET    | /api/bookings/<id>     | Get booking                                    |
| PUT    | /api/bookings/<id>     | Reschedule / update status                     |
| DELETE | /api/bookings/<id>     | Delete booking                                 |

**Valid statuses:** `PENDING`, `CONFIRMED`, `COMPLETED`, `CANCELLED`

---

### Lab Reports (`/api/lab`)
| Method | URL               | Description                          |
|--------|-------------------|--------------------------------------|
| GET    | /api/lab/         | List reports (?patient_id, ?staff_id)|
| POST   | /api/lab/         | Publish lab report                   |
| GET    | /api/lab/<id>     | Get report                           |
| PUT    | /api/lab/<id>     | Update report                        |
| DELETE | /api/lab/<id>     | Delete report                        |

---

### Billing (`/api/billing`)
| Method | URL                    | Description                               |
|--------|------------------------|-------------------------------------------|
| GET    | /api/billing/          | List payments (?patient_id, ?status)      |
| POST   | /api/billing/          | Create payment record                     |
| GET    | /api/billing/<id>      | Get payment                               |
| PUT    | /api/billing/<id>      | Update payment (mark PAID, etc.)          |
| DELETE | /api/billing/<id>      | Delete payment                            |
| GET    | /api/billing/summary   | Revenue summary (totals by method/status) |

**Valid statuses:** `PENDING`, `PAID`, `PARTIAL`, `WAIVED`  
**Valid methods:** `CASH`, `MPESA`, `BANK`, `INSURANCE`, `SHA`

---

### Drug Inventory (`/api/inventory`)
| Method | URL                        | Description                              |
|--------|----------------------------|------------------------------------------|
| GET    | /api/inventory/            | List drugs (?search=, ?low_stock=10)     |
| POST   | /api/inventory/            | Add drug                                 |
| GET    | /api/inventory/<id>        | Get drug                                 |
| PUT    | /api/inventory/<id>        | Update drug (restock, edit details)      |
| DELETE | /api/inventory/<id>        | Remove drug                              |
| GET    | /api/inventory/expiring    | Drugs expiring within ?days=30           |

---

### Pharmacy (`/api/pharmacy`)
| Method | URL                     | Description                                    |
|--------|-------------------------|------------------------------------------------|
| GET    | /api/pharmacy/          | List prescriptions (?patient_id, ?staff_id)    |
| POST   | /api/pharmacy/          | Issue prescription (auto-decrements drug stock)|
| GET    | /api/pharmacy/<id>      | Get prescription                               |
| PUT    | /api/pharmacy/<id>      | Update prescription                            |
| DELETE | /api/pharmacy/<id>      | Delete prescription                            |

---

### SHA Claims (`/api/sha`)
| Method | URL              | Description                           |
|--------|------------------|---------------------------------------|
| GET    | /api/sha/        | List claims (?patient_id, ?status)    |
| POST   | /api/sha/        | Submit SHA claim (auto-generates ref) |
| GET    | /api/sha/<id>    | Get claim                             |
| PUT    | /api/sha/<id>    | Update claim (approve/reject/process) |
| DELETE | /api/sha/<id>    | Delete claim                          |

**Valid statuses:** `SUBMITTED`, `UNDER_REVIEW`, `APPROVED`, `REJECTED`, `PAID`  
**Valid coverage types:** `FULL`, `PARTIAL`

---

## Response Format

All responses follow this structure:

```json
{
  "success": true,
  "message": "...",
  "data": { ... }
}
```

Paginated lists return:
```json
{
  "success": true,
  "data": {
    "items": [...],
    "total": 50,
    "page": 1,
    "pages": 3,
    "per_page": 20
  }
}
```

---

## Demo Credentials (after seeding)

| Name           | Email                     | Password   | Role          |
|----------------|---------------------------|------------|---------------|
| Amina Ochieng  | amina@jamii.co.ke         | jamii2024  | Doctor        |
| Francis Otieno | francis@jamii.co.ke       | jamii2024  | Administrator |
| Grace Njeri    | grace@jamii.co.ke         | jamii2024  | Receptionist  |
| Hassan Ali     | hassan@jamii.co.ke        | jamii2024  | Accountant    |

---

## Business Logic Highlights

- **Pharmacy** automatically decrements `drug_inventory.quantity` when a prescription is issued. If stock is insufficient, the request is rejected.
- **SHA Claims** auto-generate a unique `claim_reference` (format `SHA-XXXXXXXXXX`) if one is not provided.
- **Patient Summary** endpoint aggregates all linked records (bookings, lab reports, billing, prescriptions, SHA claims) in a single call.
- **Inventory expiry alert** endpoint surfaces drugs expiring within a configurable number of days.
- **Billing summary** provides revenue totals grouped by payment method and status for the accountant dashboard.
