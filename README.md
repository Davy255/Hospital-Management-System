# 🏥 Hospital Management System

A comprehensive, full-stack hospital management solution built with **Flask** (backend), **Vue.js 3** (frontend), and **SQLite** (database). Designed for multi-role access control with specialized dashboards for doctors, pharmacists, receptionists, finance staff, and nurses.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org)
[![Vue 3](https://img.shields.io/badge/Vue-3-green.svg)](https://vuejs.org)

## 🌟 Features

### Multi-Role Access Control (RBAC)
- **Doctor**: Patient management, lab reports, prescriptions, appointment scheduling
- **Pharmacist**: Prescription dispensing, drug inventory management, stock alerts
- **Receptionist**: Patient registration, appointment booking, check-in management
- **Finance**: Payment processing, debtor tracking, revenue reports
- **Nurse**: Dashboard access, basic hospital operations

### Core Modules
- 📅 **Appointment Booking** - Schedule appointments with availability checking
- 👥 **Patient Management** - Complete patient records and medical history
- 💊 **Pharmacy Management** - Drug inventory, prescriptions, low-stock alerts
- 💳 **Billing & Finance** - Payment tracking, revenue reports, debtor management
- 🔬 **Lab Reports** - Medical test documentation and tracking
- 🛡️ **Insurance Claims** - Insurance tracking and claim management
- 🔐 **JWT Authentication** - Secure token-based authentication

## 🏗️ Tech Stack

**Backend:**
- Flask 3.0.3
- SQLAlchemy 2.0.49 (ORM)
- Flask-JWT-Extended 4.6.0 (Authentication)
- Flask-Bcrypt 1.0.1 (Password hashing)
- SQLite

**Frontend:**
- Vue.js 3.4.21
- Vite 5.1.0
- Tailwind CSS 3.4.1
- Pinia 2.1.7 (State management)
- Vue Router 4.3.2
- Axios 1.6.5

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+ & npm
- Git

### Backend Setup

```bash
# Clone repository
git clone https://github.com/yourusername/hospital-management-system.git
cd hospital-management-system

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Initialize database
python init_db.py

# Seed sample data
python seed_db.py

# Start Flask server
python run.py
```

Backend runs on: `http://localhost:5000`

### Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend runs on: `http://localhost:3000`

## 📝 Demo Credentials

All demo accounts use password: `password123`

| Email | Role | Use Case |
|-------|------|----------|
| doctor@hospital.com | Doctor | Patient care, lab reports, prescriptions |
| receptionist@hospital.com | Receptionist | Patient registration, appointments |
| pharmacist@hospital.com | Pharmacist | Prescription dispensing, inventory |
| finance@hospital.com | Finance | Billing, payments, reports |
| nurse@hospital.com | Nurse | Hospital operations |

## 📁 Project Structure

```
hospital-management-system/
├── app/
│   ├── routes/
│   │   ├── auth_routes.py
│   │   ├── doctor_routes.py
│   │   ├── receptionist_routes.py
│   │   ├── pharmacy_detailed_routes.py
│   │   ├── finance_routes.py
│   │   ├── booking_routes.py
│   │   └── ...
│   ├── models.py
│   ├── utils.py
│   └── __init__.py
├── frontend/
│   ├── src/
│   │   ├── views/
│   │   ├── components/
│   │   ├── stores/
│   │   ├── router/
│   │   ├── services/
│   │   └── App.vue
│   ├── vite.config.js
│   └── package.json
├── instance/
│   └── hospital_ms.db
├── config/
│   └── config.py
├── run.py
├── requirements.txt
└── README.md
```

## 🔐 Authentication

The system uses **JWT (JSON Web Tokens)** for stateless authentication:

- Tokens expire after **24 hours**
- Passwords are hashed using **bcrypt** ($2b$12$...)
- CORS enabled for all `/api/*` endpoints
- Token automatically injected in request headers via Axios interceptor

## 🗄️ Database Schema

### Key Tables
- `users` - User accounts with role-based access
- `patients` - Patient information and medical records
- `bookings` - Appointment scheduling and management
- `drug_inventory` - Pharmacy stock management
- `pharmacy_prescriptions` - Prescription tracking
- `billing_payments` - Payment records
- `lab_reports` - Medical test results
- `sha_claims` - Insurance claims

## 🌐 API Endpoints

### Authentication
- `POST /api/auth/login` - User login
- `POST /api/auth/register` - User registration
- `GET /api/auth/me` - Get current user profile

### Doctor Routes
- `GET /api/doctor/patients` - List doctor's patients
- `GET /api/doctor/bookings` - Doctor's appointments
- `POST /api/doctor/lab-reports` - Create lab report
- `POST /api/doctor/prescriptions` - Create prescription

### Pharmacy Routes
- `GET /api/pharmacy/prescriptions` - Pending prescriptions
- `PUT /api/pharmacy/prescriptions/<id>/dispense` - Dispense prescription
- `GET /api/pharmacy/inventory` - Drug inventory
- `GET /api/pharmacy/inventory/low-stock` - Low stock alerts

### Finance Routes
- `GET /api/finance/payments` - Payment history
- `GET /api/finance/summary` - Revenue summary
- `GET /api/finance/patients/debt` - Debtors list
- `GET /api/finance/reports/daily` - Daily reports

### Receptionist Routes
- `GET /api/receptionist/patients` - All patients
- `POST /api/receptionist/patients` - Register patient
- `GET /api/receptionist/bookings` - All appointments
- `POST /api/receptionist/bookings` - Create appointment

### Appointment Booking
- `GET /api/bookings/availability` - Check available slots
- `POST /api/bookings/` - Create appointment
- `PUT /api/bookings/<id>/check-in` - Check-in patient

See [API_DOCUMENTATION.md](./API_DOCUMENTATION.md) for complete endpoint details.

## 🏗️ Architecture

The system follows a **three-tier architecture**:

```
┌─────────────────────────────────────┐
│      Frontend (Vue.js 3)            │
│  - Composition API                  │
│  - Tailwind CSS Styling             │
│  - Pinia State Management           │
└─────────────────────────────────────┘
           ↕ REST API
┌─────────────────────────────────────┐
│    Backend (Flask + SQLAlchemy)     │
│  - JWT Authentication               │
│  - Role-Based Access Control        │
│  - Business Logic                   │
└─────────────────────────────────────┘
           ↕ ORM
┌─────────────────────────────────────┐
│    Database (SQLite)                │
│  - 9 Tables                         │
│  - Relationships & Constraints      │
└─────────────────────────────────────┘
```

See [ARCHITECTURE.md](./ARCHITECTURE.md) for detailed architecture documentation.

## 🧪 Testing

Run the role-based test script:

```bash
python test_roles.py
```

This tests all 5 roles and their respective modules.

## 📚 Documentation

- [Setup Instructions](./SETUP.md) - Detailed installation guide
- [API Documentation](./API_DOCUMENTATION.md) - Complete API reference
- [Architecture Guide](./ARCHITECTURE.md) - System design and structure
- [Features Guide](./FEATURES.md) - Detailed feature descriptions
- [Contributing Guidelines](./CONTRIBUTING.md) - How to contribute

## 🐛 Known Issues & Limitations

- SQLite is suitable for development; consider PostgreSQL for production
- Maximum 100 records per page (pagination)
- Email notifications not implemented (placeholder structure exists)
- Real-time updates use polling (consider WebSocket upgrade)

## 🚦 Roadmap

- [ ] Email notifications for appointments and payments
- [ ] SMS alerts for critical updates
- [ ] Real-time WebSocket updates
- [ ] Mobile app (React Native)
- [ ] Advanced analytics and reporting
- [ ] Drug interaction checking
- [ ] Telemedicine module
- [ ] Patient portal

## 🤝 Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](./CONTRIBUTING.md) for guidelines.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](./LICENSE) file for details.

## 👥 Team

- **Full-stack Developer** - Initial development and RBAC implementation

## 💬 Support

For questions or issues:
- 📧 Email: support@hospitalsystem.dev
- 🐛 [Open an Issue](https://github.com/yourusername/hospital-management-system/issues)
- 💬 [Discussions](https://github.com/yourusername/hospital-management-system/discussions)

## 🙏 Acknowledgments

- Flask and Vue.js communities
- SQLAlchemy for excellent ORM
- Tailwind CSS for styling
- All contributors and users

---

**Made with ❤️ for better healthcare management**
