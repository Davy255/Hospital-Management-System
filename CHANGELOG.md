# Changelog

All notable changes to the Hospital Management System are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-05-20

### Initial Release

#### Added

**Core Features:**
- ✅ Multi-role access control (RBAC) with 5 roles: Doctor, Pharmacist, Receptionist, Finance, Nurse
- ✅ JWT-based authentication with 24-hour token expiry
- ✅ Complete patient management system
- ✅ Appointment booking with availability checking
- ✅ Prescription management with automatic inventory deduction
- ✅ Pharmacy inventory management with stock alerts
- ✅ Drug expiry tracking (30-day alerts)
- ✅ Financial management and revenue reporting
- ✅ Lab reports documentation
- ✅ Debtor tracking and payment management

**Backend (Flask):**
- RESTful API with 9 route blueprints
- SQLAlchemy ORM with 9 database tables
- Role-based access control decorators
- CORS enabled for cross-origin requests
- Database migrations with Flask-Migrate
- Password hashing with bcrypt
- Comprehensive error handling

**Frontend (Vue.js 3):**
- Composition API components
- Tailwind CSS responsive design
- Pinia state management for authentication
- Vue Router with 25+ protected routes
- Axios HTTP client with JWT interceptor
- Role-specific navigation and dashboards
- Loading states and error handling
- Responsive mobile-friendly UI

**Database:**
- SQLite for development
- 9 normalized tables with relationships
- Automatic timestamp tracking
- Foreign key constraints

**Documentation:**
- README.md with quick start
- SETUP.md for installation instructions
- API_DOCUMENTATION.md with all endpoints
- ARCHITECTURE.md with system design
- FEATURES.md with use cases
- CONTRIBUTING.md with contribution guidelines
- This CHANGELOG.md

#### Fixed

**Critical Issues:**
- Fixed CORS preflight errors for API requests
- Fixed JWT token signature mismatch on server restart
- Fixed doctor dashboard 401 authentication errors
- Fixed all view components to use configured API service
- Fixed pharmacy root endpoint missing (404 error)

**Backend Fixes:**
- Database schema migration to add missing columns
- Proper error responses for unauthorized access
- Role validation on all protected endpoints

**Frontend Fixes:**
- Replaced plain axios imports with configured api service
- Fixed escaped quotes in Vue templates
- Added proper error handling for API calls
- Fixed token persistence across page reloads

#### Known Limitations

- SQLite not recommended for production (consider PostgreSQL)
- Maximum 100 records per page (pagination limit)
- Email notifications not implemented
- SMS alerts not implemented
- Real-time updates use polling (WebSocket recommended for production)
- No image/file upload support
- No patient portal

### Technology Stack

**Backend:**
- Flask 3.0.3
- Flask-SQLAlchemy 3.1.1
- Flask-JWT-Extended 4.6.0
- Flask-Bcrypt 1.0.1
- Flask-CORS 6.0.2
- Flask-Migrate 4.0.7
- Python 3.8+

**Frontend:**
- Vue.js 3.4.21
- Vite 5.1.0
- Tailwind CSS 3.4.1
- Pinia 2.1.7
- Vue Router 4.3.2
- Axios 1.6.5
- Node.js 16+

**Database:**
- SQLite (Development)
- PostgreSQL (Production Ready)

### Demo Data

- 5 test users with all roles
- 2 sample patients
- 1 appointment example
- 2 drug inventory items
- 1 sample prescription
- 1 billing payment record
- 1 insurance claim

### Test Credentials

All accounts use password: `password123`

```
doctor@hospital.com → Doctor role
receptionist@hospital.com → Receptionist role
pharmacist@hospital.com → Pharmacist role
finance@hospital.com → Finance role
nurse@hospital.com → Nurse role
```

---

## [0.9.0] - 2026-05-19

### Pre-Release (Beta)

#### Added

- Basic RBAC system with role decorators
- Authentication routes (login, register)
- Patient management routes
- Booking system with conflict checking
- Pharmacy routes with inventory
- Finance routes with reporting
- Frontend components for all roles
- Pinia state management
- Vue Router with role guards

#### Known Issues

- CORS errors on some endpoints
- JWT token issues after server restart
- Doctor dashboard showing 0s
- Import path issues in view components
- Pharmacy module not loading

---

## [Unreleased] - Upcoming Features

### Planned for Version 1.1.0

#### Features to Add

- **Email Notifications**
  - Appointment reminders (24h before)
  - Payment receipts
  - Prescription ready alerts
  - Doctor notes to patient

- **SMS Alerts**
  - Appointment reminders
  - Payment confirmations
  - Lab result notifications
  - Emergency alerts

- **Real-time Updates**
  - WebSocket for live dashboard
  - Instant appointment notifications
  - Stock level monitoring
  - Payment processing updates

- **Advanced Analytics**
  - Doctor performance metrics
  - Patient satisfaction surveys
  - Revenue trend analysis
  - Appointment success rate

- **Telemedicine Module**
  - Video consultations (Zoom/Jitsi integration)
  - Remote prescriptions
  - Virtual lab report discussions
  - Chat messaging

- **Patient Portal**
  - Self-service appointment booking
  - Medical history access
  - Payment history view
  - Prescription downloads
  - Lab result access

- **Admin Dashboard**
  - System configuration
  - User management
  - Role management
  - Database backups
  - System logs

### Planned for Version 2.0.0

- **Mobile App**
  - React Native application
  - Offline functionality
  - Push notifications
  - Appointment reminders
  - Medical history access

- **Advanced Inventory**
  - Barcode scanning
  - Automated ordering
  - Supplier integration
  - Cost tracking
  - Waste management

- **Electronic Medical Records (EMR)**
  - Complete patient history
  - Diagnosis tracking
  - Treatment plans
  - Medical imaging
  - Genetic information

- **Integration**
  - USSD for SMS-based services
  - PayPal/Stripe integration
  - Mpesa integration
  - Insurance company APIs
  - Government health records

- **Machine Learning**
  - Disease prediction
  - Treatment recommendations
  - Appointment no-show prediction
  - Revenue forecasting

---

## Version Guidelines

### Semantic Versioning

- **MAJOR** (1.0.0) - Breaking changes, major new features
- **MINOR** (1.1.0) - New features, backwards compatible
- **PATCH** (1.0.1) - Bug fixes, patches

### Release Schedule

- **Patch releases** - As needed for critical bugs (weekly)
- **Minor releases** - Every 2-3 months with new features
- **Major releases** - Every 6-12 months with major updates

---

## Migration Guide

### From 0.9.0 to 1.0.0

No breaking changes. Simply pull the latest code:

```bash
git pull origin main
pip install -r requirements.txt
cd frontend && npm install && cd ..
python init_db.py
python seed_db.py
```

---

## Contributors

- **Initial Developer** - Full-stack implementation
- **Community Contributors** - Forthcoming

---

## Reporting Issues

Found a bug or have suggestions? Please:

1. Check existing [issues](https://github.com/yourusername/hospital-management-system/issues)
2. Provide clear reproduction steps
3. Include environment information
4. Attach screenshots/logs if applicable

See [CONTRIBUTING.md](./CONTRIBUTING.md) for detailed guidelines.

---

## Support

- 📧 **Email:** support@hospitalsystem.dev
- 🐛 **GitHub Issues:** [Create issue](https://github.com/yourusername/hospital-management-system/issues)
- 💬 **Discussions:** [Start discussion](https://github.com/yourusername/hospital-management-system/discussions)
- 📚 **Documentation:** [Read docs](./README.md)

---

## License

This project is licensed under the MIT License - see [LICENSE](./LICENSE) file for details.

---

**Last Updated: May 20, 2026**

[Unreleased]: https://github.com/yourusername/hospital-management-system/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/yourusername/hospital-management-system/releases/tag/v1.0.0
[0.9.0]: https://github.com/yourusername/hospital-management-system/releases/tag/v0.9.0
