# 🏗️ Architecture & Design

Comprehensive overview of the Hospital Management System architecture, design patterns, and technical decisions.

## Table of Contents
- [System Architecture](#system-architecture)
- [Frontend Architecture](#frontend-architecture)
- [Backend Architecture](#backend-architecture)
- [Database Design](#database-design)
- [Authentication & Security](#authentication--security)
- [Design Patterns](#design-patterns)
- [Data Flow](#data-flow)
- [Deployment Architecture](#deployment-architecture)

## System Architecture

### Three-Tier Architecture

```
┌─────────────────────────────────────────────────────┐
│         PRESENTATION LAYER (Vue.js 3)               │
│  • Vue components with Composition API              │
│  • Tailwind CSS for styling                         │
│  • Vue Router for navigation                        │
│  • Role-based view guards                           │
└────────────────────┬────────────────────────────────┘
                     │ REST API / JSON
                     │ HTTP over CORS
                     ↓
┌─────────────────────────────────────────────────────┐
│      BUSINESS LOGIC LAYER (Flask)                   │
│  • Route handlers (Blueprints)                      │
│  • JWT authentication                               │
│  • RBAC decorators                                  │
│  • Business logic & validation                      │
└────────────────────┬────────────────────────────────┘
                     │ SQLAlchemy ORM
                     │ SQL queries
                     ↓
┌─────────────────────────────────────────────────────┐
│       DATA ACCESS LAYER (SQLAlchemy)                │
│  • ORM models & relationships                       │
│  • Query optimization                               │
│  • Database abstraction                             │
└────────────────────┬────────────────────────────────┘
                     │ SQL
                     ↓
┌─────────────────────────────────────────────────────┐
│        DATABASE LAYER (SQLite/PostgreSQL)           │
│  • 9 normalized tables                              │
│  • Constraints & indexes                            │
│  • Data persistence                                 │
└─────────────────────────────────────────────────────┘
```

## Frontend Architecture

### Component Structure

```
src/
├── App.vue (Root component)
├── views/
│   ├── LoginView.vue
│   ├── DashboardView.vue
│   ├── DoctorView.vue
│   ├── DoctorPatientsView.vue
│   ├── AppointmentsView.vue
│   ├── ReceptionistView.vue
│   ├── PharmacyView.vue
│   ├── InventoryView.vue
│   ├── FinanceView.vue
│   ├── PaymentsView.vue
│   └── [11+ more views]
├── components/
│   └── [Reusable UI components]
├── stores/
│   └── auth.js (Pinia store)
├── router/
│   └── index.js (Vue Router config)
├── services/
│   └── api.js (Axios configuration)
└── styles/
    └── [Tailwind CSS]
```

### State Management (Pinia)

```javascript
// stores/auth.js
export const useAuthStore = defineStore('auth', () => {
  const token = ref(localStorage.getItem('token'))
  const user = ref(JSON.parse(localStorage.getItem('user')))

  // Computed properties
  const isAuthenticated = computed(() => !!token.value)
  const userRole = computed(() => user.value?.role || null)

  // Actions
  const login = async (email, password) => { /* ... */ }
  const logout = () => { /* ... */ }
  const hasRole = (roles) => { /* ... */ }

  return { token, user, isAuthenticated, userRole, login, logout, hasRole }
})
```

### Routing with Role Guards

```javascript
// router/index.js
const routes = [
  {
    path: '/login',
    component: LoginView,
    meta: { requiresAuth: false }
  },
  {
    path: '/dashboard',
    component: DashboardView,
    meta: { requiresAuth: true }
  },
  {
    path: '/doctor',
    component: DoctorView,
    meta: { requiresAuth: true, roles: ['doctor'] }
  }
]

router.beforeEach((to, from, next) => {
  const authStore = useAuthStore()
  
  if (to.meta.requiresAuth && !authStore.isAuthenticated) {
    next('/login')
  } else if (to.meta.roles && !authStore.hasRole(to.meta.roles)) {
    next('/dashboard')
  } else {
    next()
  }
})
```

### API Communication

```javascript
// services/api.js
const api = axios.create({
  baseURL: 'http://localhost:5000/api'
})

// Request interceptor: Add JWT token
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

// Response interceptor: Handle errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Token expired, redirect to login
    }
    return Promise.reject(error)
  }
)
```

## Backend Architecture

### Flask Blueprint Pattern

```
app/
├── __init__.py (App factory)
├── models.py (SQLAlchemy models)
├── utils.py (Shared utilities)
└── routes/
    ├── auth_routes.py
    ├── doctor_routes.py
    ├── receptionist_routes.py
    ├── pharmacy_detailed_routes.py
    ├── finance_routes.py
    ├── booking_routes.py
    └── [more routes...]
```

### RBAC Decorator Pattern

```python
# app/utils.py
def require_role(*allowed_roles):
    """Decorator to enforce role-based access control"""
    def decorator(fn):
        @wraps(fn)
        @jwt_required()
        def wrapper(*args, **kwargs):
            current_user = get_jwt_identity()
            user = User.query.get(current_user)
            
            if user.role not in allowed_roles:
                return error("Insufficient permissions", 403)
            
            return fn(*args, **kwargs)
        return wrapper
    return decorator
```

Usage:
```python
@doctor_bp.route('/patients', methods=['GET'])
@require_role('doctor')
def list_patients():
    """Only doctors can access"""
    pass
```

### Request/Response Wrapper

```python
# app/utils.py
def success(data, message=None, status=200):
    return {
        'success': True,
        'data': data,
        'message': message
    }, status

def error(message, status=400):
    return {
        'success': False,
        'error': message
    }, status
```

### Blueprint Registration

```python
# app/__init__.py
def create_app(config=None):
    app = Flask(__name__)
    
    # Enable CORS
    CORS(app, resources={r"/api/*": {"origins": "*"}})
    
    # Initialize extensions
    db.init_app(app)
    jwt.init_app(app)
    bcrypt.init_app(app)
    
    # Register blueprints
    from app.routes.auth_routes import auth_bp
    from app.routes.doctor_routes import doctor_bp
    # ... etc
    
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(doctor_bp, url_prefix="/api/doctor")
    # ... etc
    
    return app
```

## Database Design

### Entity-Relationship Diagram

```
User (users)
├─── Staff (staff)
│    ├─ doctor_routes references
│    └─ pharmacy_routes references
├─ Booking (bookings)
│  └─ references Patient
│  └─ references Staff (doctor)
└─ auth_routes references

Patient (patients)
├─ Booking (bookings) 1:N
├─ LabReport (lab_reports) 1:N
├─ PharmacyPrescription (pharmacy_prescriptions) 1:N
└─ BillingPayment (billing_payments) 1:N

Staff (staff)
├─ DrugInventory (drug_inventory) 1:N
├─ LabReport (lab_reports) 1:N
├─ PharmacyPrescription (pharmacy_prescriptions) 1:N
└─ Booking (bookings) 1:N

DrugInventory (drug_inventory)
└─ PharmacyPrescription (pharmacy_prescriptions) 1:N
```

### Database Tables

| Table | Purpose | Rows |
|-------|---------|------|
| `users` | User accounts with roles | 5 |
| `staff` | Staff member details | 5 |
| `patients` | Patient information | 2+ |
| `bookings` | Appointments | 1+ |
| `lab_reports` | Medical test results | 0+ |
| `drug_inventory` | Pharmacy stock | 2+ |
| `pharmacy_prescriptions` | Prescription records | 1+ |
| `billing_payments` | Payment history | 1+ |
| `sha_claims` | Insurance claims | 1+ |

### Key Schema Features

- **Normalization**: 3NF (Third Normal Form)
- **Relationships**: Foreign key constraints enforced
- **Timestamps**: `created_at`, `updated_at` tracking
- **Soft Deletes**: Optional (not currently implemented)
- **Indexing**: Primary keys, foreign keys, role field

## Authentication & Security

### JWT Authentication Flow

```
1. Client sends credentials
   POST /api/auth/login
   { email, password }

2. Server validates
   - Hash password with bcrypt
   - Compare with stored hash
   - Generate JWT token

3. Return token
   {
     token: "eyJ0eXAiOiJKV1Q...",
     user: { id, email, role }
   }

4. Client stores token
   localStorage.setItem('token', token)

5. Client sends token with requests
   Authorization: Bearer <token>

6. Server validates token
   - Decode JWT
   - Verify signature
   - Check expiration
   - Enforce role permissions

7. Execute protected endpoint
```

### Security Features

- **Password Hashing**: bcrypt with 12 salt rounds ($2b$12$...)
- **JWT Tokens**: HS256 algorithm, 24-hour expiry
- **CORS**: Enabled for `/api/*` endpoints
- **Role-Based Access Control**: Decorator-based enforcement
- **Token Injection**: Automatic via Axios interceptor
- **Secure Cookies**: HTTPOnly, Secure flags (production)

### Password Hashing Example

```python
from flask_bcrypt import Bcrypt

bcrypt = Bcrypt()

# Hash password on registration
password_hash = bcrypt.generate_password_hash('password123')
# Output: $2b$12$...

# Verify password on login
if bcrypt.check_password_hash(password_hash, provided_password):
    # Password matches
```

## Design Patterns

### 1. Repository Pattern (DAO)

Models act as repositories for data access:

```python
# app/models.py
class User(db.Model):
    @staticmethod
    def by_email(email):
        return User.query.filter_by(email=email).first()
    
    def to_dict(self):
        return {
            'user_id': self.user_id,
            'email': self.email,
            'role': self.role
        }
```

### 2. Service Layer Pattern

Business logic in route handlers:

```python
@doctor_bp.route('/lab-reports', methods=['POST'])
@require_role('doctor')
def create_lab_report():
    # Validation
    data = request.get_json()
    if not data.get('patient_id'):
        return error("Patient ID required")
    
    # Business logic
    report = LabReport(
        patient_id=data['patient_id'],
        test_name=data['test_name'],
        # ...
    )
    
    # Persistence
    db.session.add(report)
    db.session.commit()
    
    # Response
    return success(report.to_dict(), "Report created", 201)
```

### 3. Dependency Injection (Implicit)

```python
# JWT and current user accessed via flask-jwt-extended
@require_role('doctor')
def some_endpoint():
    current_user = get_jwt_identity()
    user = User.query.get(current_user)
    # Use current_user and user
```

### 4. Decorator Pattern (Middleware)

```python
@jwt_required()
@require_role('doctor')
def protected_endpoint():
    pass
```

Executes in reverse order:
1. `require_role` checks role
2. `jwt_required` validates token

### 5. Factory Pattern

```python
# app/__init__.py
def create_app(config=None):
    """Factory function to create Flask app"""
    app = Flask(__name__)
    # Configure app
    return app
```

## Data Flow

### Authentication Flow

```
┌─ LOGIN ─────────────────────────────────────────┐
│                                                  │
│  1. Frontend: POST /api/auth/login               │
│     { email, password }                          │
│                                                  │
│  2. Backend: Validate credentials                │
│     - Query User by email                        │
│     - bcrypt.check_password_hash()               │
│     - Generate JWT token                         │
│                                                  │
│  3. Backend: Return token & user data            │
│     { token, user { id, email, role } }          │
│                                                  │
│  4. Frontend: Store token                        │
│     localStorage.setItem('token', token)         │
│                                                  │
│  5. Frontend: Store user                         │
│     localStorage.setItem('user', JSON.stringify) │
│                                                  │
└──────────────────────────────────────────────────┘
```

### Appointment Booking Flow

```
┌─ APPOINTMENT BOOKING ──────────────────────────┐
│                                                │
│  1. Receptionist: Check availability            │
│     GET /api/bookings/availability              │
│     Query existing bookings for time slot       │
│     Return available slots (30-min intervals)   │
│                                                │
│  2. Receptionist: Create appointment            │
│     POST /api/bookings/                         │
│     Create Booking record                       │
│     Status: PENDING                             │
│                                                │
│  3. Doctor: Confirm/view appointment            │
│     GET /api/doctor/bookings                    │
│     Display in schedule                         │
│     Status: CONFIRMED                           │
│                                                │
│  4. Receptionist: Check-in patient              │
│     PUT /api/receptionist/bookings/<id>/check-in│
│     Update status: CHECKED_IN                   │
│                                                │
│  5. Doctor: Complete appointment                │
│     PUT /api/doctor/bookings/<id>/complete      │
│     Update status: COMPLETED                    │
│     Add notes and prescriptions                 │
│                                                │
└────────────────────────────────────────────────┘
```

### Pharmacy Workflow

```
┌─ PHARMACY WORKFLOW ────────────────────────────┐
│                                                │
│  1. Doctor: Create prescription                 │
│     POST /api/doctor/prescriptions              │
│     Patient + Drug + Dose                       │
│     Status: PENDING                             │
│                                                │
│  2. Pharmacist: View pending prescriptions      │
│     GET /api/pharmacy/prescriptions             │
│     List for dispensing                         │
│                                                │
│  3. Pharmacist: Check inventory                 │
│     GET /api/pharmacy/inventory                 │
│     Verify drug availability                    │
│                                                │
│  4. Pharmacist: Dispense prescription           │
│     PUT /api/pharmacy/prescriptions/<id>/dispense
│     Deduct from inventory                       │
│     Status: DISPENSED                           │
│                                                │
│  5. System: Check stock levels                  │
│     GET /api/pharmacy/inventory/low-stock       │
│     Alert if below threshold (10 units)         │
│                                                │
└────────────────────────────────────────────────┘
```

## Deployment Architecture

### Development

```
Developer Machine
├─ Flask (port 5000)
│  └─ SQLite (instance/hospital_ms.db)
└─ Vue.js Dev Server (port 3000)
   └─ Hot Module Replacement (HMR)
```

### Production

```
┌──────────────────────────┐
│  Client Browser          │
│  (Vue.js SPA)            │
└───────────┬──────────────┘
            │ HTTPS
            ↓
┌──────────────────────────┐
│  CDN / Static Hosting    │
│  (dist/ folder)          │
└──────────────────────────┘
            │ HTTPS/REST API
            ↓
┌──────────────────────────┐
│  Load Balancer / Nginx   │
│  (Port 443)              │
└───────────┬──────────────┘
            │
      ┌─────┴─────┐
      ↓           ↓
┌──────────┐  ┌──────────┐
│Gunicorn  │  │Gunicorn  │
│(Port 5000)  │(Port 5001)
│Flask App │  │Flask App │
└────┬─────┘  └────┬─────┘
     └─────┬──────┘
          ↓
   ┌──────────────┐
   │ PostgreSQL   │
   │ (Production) │
   └──────────────┘
```

### Docker Deployment

```dockerfile
# backend/Dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "run:app"]
```

```dockerfile
# frontend/Dockerfile
FROM node:16-alpine as build
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

## Performance Considerations

### Frontend Optimization
- Code splitting with Vue Router
- Lazy loading components
- Vite for fast development
- Tailwind CSS purging

### Backend Optimization
- Database query optimization
- Connection pooling (SQLAlchemy)
- Caching strategies (future)
- Async tasks (future)

### Database Optimization
- Indexes on foreign keys
- Query pagination (100 records/page)
- Connection limits

## Future Enhancements

1. **Caching Layer** - Redis for sessions and frequently accessed data
2. **Message Queue** - Celery for async tasks (email, SMS)
3. **Real-time Updates** - WebSocket for live notifications
4. **Microservices** - Split into service-oriented architecture
5. **GraphQL** - Alternative to REST API
6. **Kubernetes** - Container orchestration for scalability

---

Last Updated: May 2026
