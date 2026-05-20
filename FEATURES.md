# ✨ Features & Use Cases

Comprehensive guide to all features and typical use cases in the Hospital Management System.

## Table of Contents
- [Multi-Role Access Control](#multi-role-access-control)
- [Doctor Module](#doctor-module)
- [Receptionist Module](#receptionist-module)
- [Pharmacist Module](#pharmacist-module)
- [Finance Module](#finance-module)
- [Nurse Module](#nurse-module)
- [Core System Features](#core-system-features)
- [Use Case Examples](#use-case-examples)

## Multi-Role Access Control

The system supports **5 distinct roles** with specialized permissions:

### Role Hierarchy

```
┌─────────────────────────────────────┐
│         ADMINISTRATOR               │
│  (System configuration, backups)    │
│  [To be implemented]                │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│  DOCTOR | PHARMACIST | FINANCE      │
│  (Department heads)                 │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│  RECEPTIONIST | NURSE               │
│  (Support staff)                    │
└─────────────────────────────────────┘
```

### Permission Matrix

| Feature | Doctor | Receptionist | Pharmacist | Finance | Nurse |
|---------|--------|--------------|-----------|---------|-------|
| View Dashboard | ✅ | ✅ | ✅ | ✅ | ✅ |
| Create Patient | ❌ | ✅ | ❌ | ❌ | ❌ |
| View Patients | ✅ | ✅ | ❌ | ✅ | ❌ |
| Book Appointment | ✅ | ✅ | ❌ | ❌ | ❌ |
| Create Prescription | ✅ | ❌ | ❌ | ❌ | ❌ |
| Dispense Prescription | ❌ | ❌ | ✅ | ❌ | ❌ |
| Manage Inventory | ❌ | ❌ | ✅ | ❌ | ❌ |
| Record Payment | ❌ | ❌ | ❌ | ✅ | ❌ |
| View Reports | ❌ | ❌ | ❌ | ✅ | ❌ |

## Doctor Module

### Features

#### 👥 Patient Management
- **View Patient List** - Search and filter all patients
- **Patient Medical History** - Complete patient profile including:
  - Basic information (age, contact, medical conditions)
  - Appointment history
  - Lab reports
  - Prescriptions issued
  - Billing records
- **Search Patients** - Find by name or ID

#### 📅 Appointment Management
- **View Schedule** - Upcoming appointments
- **View Bookings** - List all appointments with status
- **Complete Appointment** - Mark appointment as completed and add notes

#### 🔬 Lab Reports
- **Create Lab Report** - Document medical test results
- **View Reports** - List all created lab reports
- **Update Report** - Edit existing reports

#### 💊 Prescriptions
- **Create Prescription** - Issue medication for patient
- **Track Prescriptions** - View all prescribed medications
- **Automatic Inventory Deduction** - Stock automatically reduced when prescribed

### Use Cases

**Use Case 1: Patient Consultation**
```
1. Doctor logs in
2. Views appointment schedule
3. Clicks on patient appointment
4. Views patient medical history
5. Notes new medical conditions
6. Creates lab report for testing
7. Issues prescription for medication
8. Marks appointment as completed
9. System generates billing record automatically
```

**Use Case 2: Follow-up Visit**
```
1. Doctor searches for returning patient
2. Reviews previous lab reports
3. Checks medication history
4. Books follow-up appointment
5. Creates new prescription if needed
```

## Receptionist Module

### Features

#### 👥 Patient Registration
- **Register New Patient** - Add new patient to system
  - Capture: Name, age, email, phone, medical conditions
  - Automatic duplicate checking
  - Patient ID auto-generation
- **Update Patient Info** - Modify existing patient records
- **Patient Search** - Find existing patients

#### 📅 Appointment Management
- **Book Appointment** - Schedule patient with doctor
  - Select doctor (staff member)
  - Choose available time slot (30-min intervals, 9AM-5PM)
  - Add service type and notes
  - System checks for conflicts automatically
- **View Appointments** - List all bookings with filtering:
  - By status (PENDING, CONFIRMED, COMPLETED, CANCELLED)
  - By date
  - By patient
- **Check-in Patient** - Mark patient as arrived
  - Updates appointment status
  - Tracks check-in time

#### 📊 Dashboard
- **Today's Bookings** - Count of appointments today
- **Pending Appointments** - Awaiting confirmation
- **Total Patients** - System-wide patient count
- **Staff Overview** - Total doctors and staff

### Use Cases

**Use Case 1: New Patient Registration**
```
1. Patient arrives at reception
2. Receptionist opens "Register Patient" form
3. Enters patient details
4. System checks for duplicates
5. Patient record created
6. Reception prints patient ID card
7. Reception schedules first appointment
```

**Use Case 2: Appointment Scheduling**
```
1. Patient requests appointment
2. Receptionist checks availability
   GET /api/bookings/availability (shows free slots)
3. Patient selects preferred time
4. Receptionist confirms appointment
5. System sends confirmation (future: email/SMS)
6. Patient arrives for appointment
7. Receptionist checks in patient
```

## Pharmacist Module

### Features

#### 💊 Prescription Management
- **View Pending Prescriptions** - List prescriptions awaiting dispensing
- **Dispense Prescription** - Mark as dispensed and update inventory
  - Automatic stock deduction
  - Tracks who dispensed and when
- **Prescription Details** - View patient, drug, and dosage information

#### 📦 Inventory Management
- **View Drug Inventory** - Complete stock listing
  - Drug name, quantity, expiry date
  - Manufacturer and supplier info
  - Search by drug name
- **Add New Drug** - Stock new medications
- **Update Stock** - Adjust quantities (received, damaged, expired)

#### ⚠️ Alerts & Monitoring
- **Low Stock Alerts** - Drugs below threshold (default: 10 units)
  - Customizable threshold
  - Sorted by stock level
- **Expiring Drugs** - Medications expiring within 30 days
  - Sorted by expiry date
  - 30-day window (customizable)

### Use Cases

**Use Case 1: Prescription Dispensing**
```
1. Pharmacist views pending prescriptions
2. Checks drug availability in inventory
3. Verifies patient information
4. Dispenses medication
5. Marks prescription as dispensed
6. System automatically deducts from stock
7. If stock low, alert generated
```

**Use Case 2: Stock Management**
```
1. Pharmacist checks low-stock alerts
2. Receives new drug shipment
3. Scans/enters drug details
4. Quantity: 500 units, Expiry: 2027-12-31
5. System adds to inventory
6. Pharmacist checks expiring drugs
7. Removes expired medications
8. Documents disposal
```

## Finance Module

### Features

#### 💰 Payment Management
- **Record Payment** - Log patient payment
  - Amount, method (Cash, M-Pesa, Insurance)
  - Date and reference number
  - Status (PENDING, COMPLETED, FAILED)
- **View Payments** - Payment history with filtering
  - By status
  - By date range
  - By patient
  - Pagination (100 per page)
- **Update Payment** - Edit payment records

#### 📊 Financial Reporting
- **Revenue Summary** - Key metrics
  - Total revenue
  - Pending payments
  - Total transactions
  - Average payment amount
  - Insurance claims approved
- **Daily Reports** - Revenue for specific date
  - Breakdown by service/doctor
  - Transaction count
  - Total collected
- **Monthly Reports** - Monthly revenue analysis
  - Daily breakdown
  - Cumulative totals
  - Payment methods
  - Comparison with previous months

#### 📋 Debtor Management
- **Debtors List** - Patients with outstanding debt
  - Amount owed
  - Days outstanding
  - Last payment date
  - Contact information
- **Debt Collection** - Track follow-ups and payments

### Use Cases

**Use Case 1: Daily Finance Reconciliation**
```
1. Finance staff opens dashboard
2. Views revenue summary (KES 250,000 collected today)
3. Views pending payments (KES 50,000)
4. Opens daily report for today's date
5. Verifies all transactions recorded
6. Generates PDF report for management
7. Reconciles with bank deposits
```

**Use Case 2: Debtor Follow-up**
```
1. Finance staff views debtors list
2. Identifies 5 patients with outstanding payments
3. Calls patients to arrange payment
4. Records partial payment
5. Updates patient status
6. Schedules follow-up date
7. Generates aging report
```

**Use Case 3: Monthly Reporting**
```
1. Finance opens reports section
2. Selects "Monthly Report" for May 2026
3. Views:
   - Daily revenue breakdown
   - Top-earning days
   - Payment methods breakdown
   - Insurance claims processed
4. Exports to Excel
5. Presents to management
```

## Nurse Module

### Features

#### 📊 Dashboard
- **System Status** - API and database connectivity
- **Basic Statistics** - Patient count, revenue, claims
- **Quick Links** - Access to common functions

#### 🏥 Operations
- **Billing Access** - View payment information
- **Insurance Management** - Track insurance claims
- Basic support for hospital operations

### Use Cases

**Use Case 1: Shift Start**
```
1. Nurse logs in
2. Views dashboard
3. Verifies system is operational
4. Notes any critical information
5. Coordinates with reception for patient flow
```

## Core System Features

### 🔐 Authentication & Security
- **JWT Tokens** - 24-hour expiry, HS256 algorithm
- **Password Hashing** - bcrypt with 12 salt rounds
- **Session Management** - localStorage-based
- **CORS** - Enabled for development/production
- **Role-Based Guards** - Frontend route protection
- **Role Decorators** - Backend endpoint protection

### 📅 Appointment Booking System
- **Smart Scheduling** - 30-minute time slots (9AM-5PM)
- **Availability Checking** - Prevents double-booking
- **Appointment Status** - PENDING → CONFIRMED → COMPLETED
- **Check-in Tracking** - Patient arrival verification
- **Notes & History** - Track appointment details

### 💊 Pharmacy Management
- **Inventory Tracking** - Real-time stock levels
- **Automatic Deductions** - Stock updated when dispensed
- **Expiry Alerts** - Drugs expiring within 30 days
- **Low Stock Alerts** - Alert at customizable threshold
- **Supplier Tracking** - Manufacturer and supplier info

### 💳 Billing & Finance
- **Automated Billing** - Records created from consultations
- **Payment Tracking** - Multiple payment methods supported
- **Debt Management** - Track outstanding balances
- **Financial Reports** - Daily and monthly analytics
- **Insurance Integration** - Claims tracking

### 🔬 Medical Records
- **Lab Reports** - Test results documentation
- **Medical History** - Complete patient timeline
- **Prescription Records** - All issued medications
- **Visit Notes** - Doctor notes and observations

### 📊 Dashboards
- **Role-Specific Views** - Customized for each role
- **Real-time Statistics** - Updated counts and metrics
- **Quick Actions** - Fast access to common tasks
- **System Status** - Health checks and connectivity

## Use Case Examples

### Example 1: Complete Patient Visit Flow

```
Timeline: 8:00 AM - 5:00 PM

08:00 - RECEPTIONIST
├─ Patient arrives at reception
├─ Checks if registered
│  └─ If not: Register new patient
│  └─ If yes: Retrieve patient record
└─ Confirms appointment or books new one

09:00 - RECEPTIONIST (Check-in)
├─ Patient checks in for appointment
├─ PUT /api/receptionist/bookings/<id>/check-in
└─ Status: CHECKED_IN

09:30 - DOCTOR (Consultation)
├─ Views patient medical history
├─ Conducts examination
├─ Creates lab report: POST /api/doctor/lab-reports
├─ Issues prescription: POST /api/doctor/prescriptions
└─ Completes appointment: PUT /api/doctor/bookings/<id>/complete

10:00 - PHARMACIST (Dispensing)
├─ Views new prescription
├─ Checks drug inventory
├─ Dispenses medication
├─ PUT /api/pharmacy/prescriptions/<id>/dispense
└─ Stock automatically reduced

10:15 - RECEPTION (Checkout)
├─ Creates billing record
├─ Records payment method
├─ Provides receipt
└─ Schedules follow-up if needed

11:00 - FINANCE (Recording)
├─ Records payment in system
├─ POST /api/finance/payments
├─ Reconciles with billing
└─ Updates revenue dashboard
```

### Example 2: Stock Management Workflow

```
Morning: LOW STOCK ALERT
├─ GET /api/pharmacy/inventory/low-stock
├─ 5 drugs below 10 units
└─ Pharmacist orders supplies

Afternoon: STOCK RECEIVED
├─ Supplier delivers 500 units Paracetamol
├─ POST /api/pharmacy/inventory
│  - drug_name: "Paracetamol"
│  - quantity: 500
│  - expiry_date: "2027-12-31"
└─ System confirms addition

Evening: EXPIRY CHECK
├─ GET /api/pharmacy/inventory/expiring
├─ 2 drugs expiring within 30 days
├─ Remove expired items
└─ Document disposal
```

### Example 3: Monthly Finance Report

```
End of Month: FINANCE REPORTING
├─ Finance staff opens reports
├─ GET /api/finance/reports/monthly?year=2026&month=5
├─ Data shows:
│  - Total Revenue: KES 1,250,000
│  - Transactions: 245
│  - Average Payment: KES 5,102
│  - Insurance Claims: KES 450,000
│  - Outstanding Debts: KES 125,000
├─ Exports report to PDF
├─ Reviews with management
└─ Plans next month strategies
```

### Example 4: Emergency Patient Flow

```
Emergency: PATIENT ARRIVES UNSCHEDULED
├─ Reception checks if registered
├─ If not registered:
│  └─ Quick register: name, age, complaint
├─ Creates urgent booking
│  ├─ POST /api/receptionist/bookings
│  ├─ Status: PENDING (urgent)
│  └─ Assigns available doctor
├─ Doctor views urgent appointments
├─ Doctor completes consultation quickly
├─ Creates prescription if needed
├─ Pharmacist dispenses medication immediately
└─ Finance records emergency charges
```

## Feature Requests & Roadmap

### Planned Features

1. **Email Notifications**
   - Appointment reminders 24h before
   - Payment receipts
   - Prescription ready alerts

2. **SMS Alerts**
   - Appointment reminders
   - Payment confirmations
   - Lab result notifications

3. **Real-time Updates**
   - WebSocket for live dashboard
   - Instant appointment notifications
   - Stock level monitoring

4. **Advanced Analytics**
   - Doctor performance metrics
   - Patient satisfaction surveys
   - Revenue trends

5. **Telemedicine**
   - Video consultations
   - Remote prescriptions
   - Virtual lab report discussions

6. **Patient Portal**
   - Self-service appointment booking
   - Medical history access
   - Payment history

7. **Mobile App**
   - React Native mobile application
   - Offline functionality
   - Push notifications

---

Last Updated: May 2026
