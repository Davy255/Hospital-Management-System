# 📚 API Documentation

Complete reference for all Hospital Management System REST API endpoints.

## Table of Contents
- [Authentication](#authentication)
- [Doctor Routes](#doctor-routes)
- [Receptionist Routes](#receptionist-routes)
- [Pharmacy Routes](#pharmacy-routes)
- [Finance Routes](#finance-routes)
- [Booking Routes](#booking-routes)
- [Patient Routes](#patient-routes)
- [Response Format](#response-format)
- [Error Handling](#error-handling)

## Base URL

```
http://localhost:5000/api
```

## Authentication

All endpoints (except `/auth/login` and `/auth/register`) require JWT token in Authorization header:

```
Authorization: Bearer <your_jwt_token>
```

### POST /auth/login

Login with email and password.

**Request:**
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "doctor@hospital.com",
    "password": "password123"
  }'
```

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
    "user": {
      "user_id": 2,
      "email": "doctor@hospital.com",
      "full_name": "Dr. John Doctor",
      "role": "doctor"
    }
  }
}
```

**Status Codes:**
- `200` - Login successful
- `400` - Invalid credentials
- `401` - Unauthorized

### POST /auth/register

Register new user account.

**Request:**
```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "newuser@hospital.com",
    "password": "password123",
    "full_name": "New User",
    "role": "receptionist"
  }'
```

**Response (201 Created):**
```json
{
  "success": true,
  "data": {
    "user_id": 6,
    "email": "newuser@hospital.com",
    "full_name": "New User",
    "role": "receptionist"
  },
  "message": "User registered successfully"
}
```

### GET /auth/me

Get current authenticated user profile.

**Request:**
```bash
curl -X GET http://localhost:5000/api/auth/me \
  -H "Authorization: Bearer <token>"
```

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "user_id": 2,
    "email": "doctor@hospital.com",
    "full_name": "Dr. John Doctor",
    "role": "doctor"
  }
}
```

---

## Doctor Routes

**Base Path:** `/api/doctor`  
**Required Role:** `doctor`

### GET /doctor/patients

List all patients (searchable).

**Query Parameters:**
- `page` (int, default: 1) - Page number
- `search` (string, optional) - Search by name

**Request:**
```bash
curl -X GET "http://localhost:5000/api/doctor/patients?page=1&search=James" \
  -H "Authorization: Bearer <token>"
```

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "data": [
      {
        "patient_id": 1,
        "full_name": "James Smith",
        "age": 45,
        "email": "james@example.com",
        "phone": "+254712345678",
        "medical_conditions": "Diabetes, Hypertension"
      }
    ],
    "page": 1,
    "total": 10,
    "pages": 1
  }
}
```

### GET /doctor/patients/<patient_id>

Get patient medical history and details.

**Request:**
```bash
curl -X GET http://localhost:5000/api/doctor/patients/1 \
  -H "Authorization: Bearer <token>"
```

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "patient_id": 1,
    "full_name": "James Smith",
    "age": 45,
    "bookings": [],
    "lab_reports": [],
    "prescriptions": [],
    "billing_records": []
  }
}
```

### GET /doctor/bookings

Get doctor's appointments.

**Query Parameters:**
- `page` (int, default: 1) - Page number
- `status` (string, optional) - Filter by status (PENDING, CONFIRMED, COMPLETED, CANCELLED)

**Request:**
```bash
curl -X GET "http://localhost:5000/api/doctor/bookings?status=CONFIRMED" \
  -H "Authorization: Bearer <token>"
```

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "data": [
      {
        "booking_id": 1,
        "patient_id": 1,
        "appointment_date": "2026-05-20",
        "appointment_time": "10:30",
        "notes": "Regular checkup",
        "status": "CONFIRMED"
      }
    ],
    "page": 1,
    "total": 5
  }
}
```

### POST /doctor/lab-reports

Create new lab report.

**Request:**
```bash
curl -X POST http://localhost:5000/api/doctor/lab-reports \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": 1,
    "test_name": "Blood Test",
    "test_result": "Normal",
    "test_date": "2026-05-20",
    "notes": "All parameters within normal range"
  }'
```

**Response (201 Created):**
```json
{
  "success": true,
  "data": {
    "report_id": 5,
    "patient_id": 1,
    "test_name": "Blood Test",
    "test_result": "Normal"
  },
  "message": "Lab report created successfully"
}
```

### GET /doctor/lab-reports

List doctor's lab reports.

**Request:**
```bash
curl -X GET http://localhost:5000/api/doctor/lab-reports \
  -H "Authorization: Bearer <token>"
```

### POST /doctor/prescriptions

Create new prescription.

**Request:**
```bash
curl -X POST http://localhost:5000/api/doctor/prescriptions \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": 1,
    "drug_name": "Paracetamol",
    "dose": "500mg",
    "frequency": "twice daily",
    "duration": "7 days"
  }'
```

**Response (201 Created):**
```json
{
  "success": true,
  "data": {
    "prescription_id": 3,
    "patient_id": 1,
    "drug_name": "Paracetamol"
  },
  "message": "Prescription created successfully"
}
```

### PUT /doctor/bookings/<booking_id>/complete

Mark appointment as completed.

**Request:**
```bash
curl -X PUT http://localhost:5000/api/doctor/bookings/1/complete \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "notes": "Patient improving, continue medication"
  }'
```

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "booking_id": 1,
    "status": "COMPLETED"
  },
  "message": "Appointment marked as completed"
}
```

---

## Receptionist Routes

**Base Path:** `/api/receptionist`  
**Required Role:** `receptionist`

### GET /receptionist/patients

List all patients (searchable).

**Request:**
```bash
curl -X GET "http://localhost:5000/api/receptionist/patients?page=1" \
  -H "Authorization: Bearer <token>"
```

### POST /receptionist/patients

Register new patient.

**Request:**
```bash
curl -X POST http://localhost:5000/api/receptionist/patients \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "full_name": "Mary Johnson",
    "age": 35,
    "email": "mary@example.com",
    "phone": "+254787654321",
    "medical_conditions": "None"
  }'
```

**Response (201 Created):**
```json
{
  "success": true,
  "data": {
    "patient_id": 5,
    "full_name": "Mary Johnson"
  },
  "message": "Patient registered successfully"
}
```

### PUT /receptionist/patients/<patient_id>

Update patient information.

**Request:**
```bash
curl -X PUT http://localhost:5000/api/receptionist/patients/5 \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "phone": "+254700000000",
    "medical_conditions": "Asthma"
  }'
```

### GET /receptionist/bookings

List all appointments.

**Query Parameters:**
- `status` (string, optional) - Filter by status
- `date` (string, optional) - Filter by date (YYYY-MM-DD)

**Request:**
```bash
curl -X GET "http://localhost:5000/api/receptionist/bookings?status=PENDING" \
  -H "Authorization: Bearer <token>"
```

### POST /receptionist/bookings

Create appointment.

**Request:**
```bash
curl -X POST http://localhost:5000/api/receptionist/bookings \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": 1,
    "staff_id": 2,
    "appointment_date": "2026-05-25",
    "appointment_time": "14:00",
    "service": "General Checkup",
    "notes": "Follow-up visit"
  }'
```

### PUT /receptionist/bookings/<booking_id>/check-in

Check in patient for appointment.

**Request:**
```bash
curl -X PUT http://localhost:5000/api/receptionist/bookings/1/check-in \
  -H "Authorization: Bearer <token>"
```

### GET /receptionist/dashboard

Get receptionist dashboard statistics.

**Request:**
```bash
curl -X GET http://localhost:5000/api/receptionist/dashboard \
  -H "Authorization: Bearer <token>"
```

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "today_bookings": 5,
    "pending_appointments": 2,
    "total_patients": 45,
    "total_staff": 12,
    "total_doctors": 4
  }
}
```

---

## Pharmacy Routes

**Base Path:** `/api/pharmacy`  
**Required Role:** `pharmacist`

### GET /pharmacy/prescriptions

List pending prescriptions for dispensing.

**Request:**
```bash
curl -X GET http://localhost:5000/api/pharmacy/prescriptions \
  -H "Authorization: Bearer <token>"
```

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "data": [
      {
        "prescription_id": 1,
        "patient_id": 1,
        "drug_name": "Paracetamol",
        "dose": "500mg twice daily",
        "status": "PENDING"
      }
    ],
    "total": 3
  }
}
```

### PUT /pharmacy/prescriptions/<prescription_id>/dispense

Mark prescription as dispensed.

**Request:**
```bash
curl -X PUT http://localhost:5000/api/pharmacy/prescriptions/1/dispense \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{}'
```

**Response (200 OK):**
```json
{
  "success": true,
  "message": "Prescription dispensed successfully"
}
```

### GET /pharmacy/inventory

List drug inventory.

**Query Parameters:**
- `page` (int, default: 1)
- `search` (string, optional) - Search by drug name

**Request:**
```bash
curl -X GET "http://localhost:5000/api/pharmacy/inventory?search=Paracetamol" \
  -H "Authorization: Bearer <token>"
```

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "data": [
      {
        "drug_id": 1,
        "drug_name": "Paracetamol",
        "quantity": 150,
        "expiry_date": "2026-12-31",
        "manufacturer": "Pharma Ltd",
        "supplier": "Med Supplies Inc"
      }
    ],
    "total": 1
  }
}
```

### POST /pharmacy/inventory

Add new drug to inventory.

**Request:**
```bash
curl -X POST http://localhost:5000/api/pharmacy/inventory \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "drug_name": "Amoxicillin",
    "quantity": 200,
    "expiry_date": "2027-06-30",
    "manufacturer": "Pharma Ltd",
    "supplier": "Med Supplies Inc"
  }'
```

### GET /pharmacy/inventory/low-stock

Get low stock alerts.

**Query Parameters:**
- `threshold` (int, default: 10) - Stock level threshold

**Request:**
```bash
curl -X GET "http://localhost:5000/api/pharmacy/inventory/low-stock?threshold=20" \
  -H "Authorization: Bearer <token>"
```

### GET /pharmacy/inventory/expiring

Get drugs expiring soon.

**Query Parameters:**
- `days` (int, default: 30) - Days until expiry

**Request:**
```bash
curl -X GET "http://localhost:5000/api/pharmacy/inventory/expiring?days=60" \
  -H "Authorization: Bearer <token>"
```

---

## Finance Routes

**Base Path:** `/api/finance`  
**Required Role:** `finance`

### GET /finance/summary

Get revenue summary and statistics.

**Request:**
```bash
curl -X GET http://localhost:5000/api/finance/summary \
  -H "Authorization: Bearer <token>"
```

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "total_revenue": 250000,
    "pending_payments": 50000,
    "total_transactions": 45,
    "average_payment": 5555.55,
    "insurance_claims_approved": 100000
  }
}
```

### GET /finance/payments

List payments with filtering.

**Query Parameters:**
- `page` (int, default: 1)
- `status` (string, optional) - PENDING, COMPLETED, FAILED
- `patient_id` (int, optional) - Filter by patient
- `start_date` (string, optional) - YYYY-MM-DD
- `end_date` (string, optional) - YYYY-MM-DD

**Request:**
```bash
curl -X GET "http://localhost:5000/api/finance/payments?status=COMPLETED&page=1" \
  -H "Authorization: Bearer <token>"
```

### POST /finance/payments

Record new payment.

**Request:**
```bash
curl -X POST http://localhost:5000/api/finance/payments \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": 1,
    "amount": 5000,
    "payment_method": "MPESA",
    "status": "COMPLETED",
    "notes": "Consultation payment"
  }'
```

**Response (201 Created):**
```json
{
  "success": true,
  "data": {
    "payment_id": 50,
    "patient_id": 1,
    "amount": 5000,
    "status": "COMPLETED"
  }
}
```

### GET /finance/patients/debt

List patients with outstanding debt.

**Request:**
```bash
curl -X GET http://localhost:5000/api/finance/patients/debt \
  -H "Authorization: Bearer <token>"
```

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "data": [
      {
        "patient_id": 1,
        "full_name": "James Smith",
        "outstanding_amount": 15000,
        "last_payment_date": "2026-04-15"
      }
    ],
    "total": 3
  }
}
```

### GET /finance/reports/daily

Get daily revenue report.

**Query Parameters:**
- `date` (string, required) - Report date (YYYY-MM-DD)

**Request:**
```bash
curl -X GET "http://localhost:5000/api/finance/reports/daily?date=2026-05-20" \
  -H "Authorization: Bearer <token>"
```

### GET /finance/reports/monthly

Get monthly revenue report.

**Query Parameters:**
- `year` (int, required)
- `month` (int, required)

**Request:**
```bash
curl -X GET "http://localhost:5000/api/finance/reports/monthly?year=2026&month=5" \
  -H "Authorization: Bearer <token>"
```

---

## Booking Routes

**Base Path:** `/api/bookings`  
**Required Role:** All authenticated users

### GET /bookings/

List appointments with filtering.

**Query Parameters:**
- `page` (int, default: 1)
- `status` (string, optional) - PENDING, CONFIRMED, COMPLETED, CANCELLED
- `date` (string, optional) - YYYY-MM-DD
- `patient_id` (int, optional)

**Request:**
```bash
curl -X GET "http://localhost:5000/api/bookings/?status=CONFIRMED" \
  -H "Authorization: Bearer <token>"
```

### POST /bookings/

Create new appointment.

**Request:**
```bash
curl -X POST http://localhost:5000/api/bookings/ \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": 1,
    "staff_id": 2,
    "appointment_date": "2026-05-25",
    "appointment_time": "10:30",
    "service": "General Checkup"
  }'
```

**Response (201 Created):**
```json
{
  "success": true,
  "data": {
    "booking_id": 5,
    "status": "PENDING"
  }
}
```

### GET /bookings/availability

Check available appointment slots.

**Query Parameters:**
- `staff_id` (int, required) - Doctor/staff ID
- `date` (string, required) - Appointment date (YYYY-MM-DD)

**Request:**
```bash
curl -X GET "http://localhost:5000/api/bookings/availability?staff_id=2&date=2026-05-25" \
  -H "Authorization: Bearer <token>"
```

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "date": "2026-05-25",
    "available_slots": [
      "09:00",
      "09:30",
      "10:00",
      "10:30",
      "14:00",
      "14:30"
    ]
  }
}
```

### PUT /bookings/<booking_id>

Update appointment.

**Request:**
```bash
curl -X PUT http://localhost:5000/api/bookings/1 \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "status": "CONFIRMED",
    "notes": "Confirmed by receptionist"
  }'
```

### DELETE /bookings/<booking_id>

Cancel appointment.

**Request:**
```bash
curl -X DELETE http://localhost:5000/api/bookings/1 \
  -H "Authorization: Bearer <token>"
```

---

## Response Format

### Success Response

```json
{
  "success": true,
  "data": {
    // Response data here
  },
  "message": "Optional success message"
}
```

### Error Response

```json
{
  "success": false,
  "error": "Error message",
  "status": 400
}
```

---

## Error Handling

### Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK - Request successful |
| 201 | Created - Resource created |
| 400 | Bad Request - Invalid parameters |
| 401 | Unauthorized - Missing/invalid token |
| 403 | Forbidden - Insufficient permissions |
| 404 | Not Found - Resource not found |
| 500 | Server Error - Internal error |

### Common Error Responses

**Missing Token:**
```json
{
  "success": false,
  "error": "Missing Authorization header",
  "status": 401
}
```

**Invalid Role:**
```json
{
  "success": false,
  "error": "Insufficient permissions",
  "status": 403
}
```

**Resource Not Found:**
```json
{
  "success": false,
  "error": "Patient not found",
  "status": 404
}
```

---

## Rate Limiting

Currently no rate limiting implemented. Consider adding for production:

```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)
```

## Pagination

List endpoints return paginated results:

```json
{
  "success": true,
  "data": {
    "data": [...],
    "page": 1,
    "per_page": 100,
    "total": 250,
    "pages": 3
  }
}
```

- Default page size: 100 records
- Maximum page size: 100 records

---

## Testing API

Use tools like:
- **cURL** (command line)
- **Postman** (GUI, recommended)
- **Thunder Client** (VS Code extension)
- **REST Client** (VS Code extension)

Example Postman setup:
1. Create new collection
2. Add requests with endpoints above
3. Set `Authorization` header to `Bearer {token}`
4. Test each endpoint

---

Last Updated: May 2026
