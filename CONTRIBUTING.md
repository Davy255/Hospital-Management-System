# 🤝 Contributing Guidelines

Thank you for your interest in contributing to the Hospital Management System! This document provides guidelines and instructions for contributing.

## Table of Contents
- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Workflow](#development-workflow)
- [Coding Standards](#coding-standards)
- [Commit Guidelines](#commit-guidelines)
- [Pull Request Process](#pull-request-process)
- [Testing](#testing)
- [Documentation](#documentation)
- [Reporting Issues](#reporting-issues)

## Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inspiring community for all. Please be respectful and constructive in all interactions.

### Expected Behavior
- Use welcoming and inclusive language
- Be respectful of differing opinions
- Accept constructive criticism gracefully
- Focus on what is best for the community
- Show empathy towards other community members

### Unacceptable Behavior
- Harassment, discrimination, or intimidation
- Offensive comments or personal attacks
- Trolling or insulting/derogatory remarks
- Publishing private information without consent
- Other conduct inappropriate for a professional setting

## Getting Started

### Prerequisites
- Git knowledge
- Python 3.8+ and Node.js 16+
- Familiarity with Flask, Vue.js, and SQLAlchemy
- Understanding of REST APIs and JWT authentication

### Fork & Clone

1. **Fork the repository**
   - Click "Fork" on GitHub
   - Clone your fork locally:
     ```bash
     git clone https://github.com/YOUR_USERNAME/hospital-management-system.git
     cd hospital-management-system
     ```

2. **Add upstream remote**
   ```bash
   git remote add upstream https://github.com/ORIGINAL_OWNER/hospital-management-system.git
   ```

3. **Keep your fork updated**
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

### Set Up Development Environment

```bash
# Backend
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -r requirements.txt

# Frontend
cd frontend
npm install

# Database
cd ..
python init_db.py
python seed_db.py
```

## Development Workflow

### 1. Create a Feature Branch

Use descriptive branch names following the pattern:

```bash
git checkout -b feature/feature-name
# or
git checkout -b fix/bug-name
# or
git checkout -b docs/documentation-name
```

**Branch Naming Convention:**
- `feature/` - New features
- `fix/` - Bug fixes
- `docs/` - Documentation updates
- `refactor/` - Code refactoring
- `test/` - Tests and test infrastructure
- `perf/` - Performance improvements

### 2. Make Changes

Write code following the standards below. Commit frequently with meaningful messages.

### 3. Keep Branch Updated

```bash
git fetch upstream
git rebase upstream/main
# or
git merge upstream/main
```

### 4. Push to Your Fork

```bash
git push origin feature/feature-name
```

### 5. Create Pull Request

See [Pull Request Process](#pull-request-process) below.

## Coding Standards

### Python (Backend)

**Style Guide:** PEP 8

```bash
# Format code
pip install black
black app/ run.py

# Check code style
pip install flake8
flake8 app/ run.py

# Type checking
pip install mypy
mypy app/
```

**Backend File Structure:**
```python
# Imports (grouped: stdlib, third-party, local)
from flask import Blueprint, request
from datetime import datetime
from app.models import User
from app.utils import require_role, error, success

# Constants
TIMEOUT = 30

# Blueprint definition
user_bp = Blueprint('users', __name__)

# Route handlers
@user_bp.route('/users', methods=['GET'])
@require_role('admin')
def list_users():
    """Get list of all users"""
    page = request.args.get('page', 1, type=int)
    users = User.query.paginate(page=page, per_page=100)
    return success(...)
```

**Naming Conventions:**
- Variables: `snake_case` (e.g., `user_id`, `patient_name`)
- Classes: `PascalCase` (e.g., `User`, `Patient`)
- Functions: `snake_case` (e.g., `list_patients()`, `create_booking()`)
- Constants: `UPPER_SNAKE_CASE` (e.g., `MAX_PAGE_SIZE`)

**Comments & Docstrings:**
```python
def create_prescription(patient_id, drug_name, dose):
    """
    Create a new prescription for patient.
    
    Args:
        patient_id (int): Patient ID
        drug_name (str): Name of drug
        dose (str): Dosage information
    
    Returns:
        dict: Prescription data with ID
    
    Raises:
        ValueError: If patient not found
    """
    if not Patient.query.get(patient_id):
        raise ValueError(f"Patient {patient_id} not found")
    
    prescription = Prescription(
        patient_id=patient_id,
        drug_name=drug_name,
        dose=dose
    )
    db.session.add(prescription)
    db.session.commit()
    return prescription.to_dict()
```

### JavaScript/Vue (Frontend)

**Style Guide:** Vue.js 3 Composition API

```javascript
// src/views/ExampleView.vue
<template>
  <div class="p-8">
    <h1 class="text-3xl font-bold mb-8">{{ title }}</h1>
    
    <div v-if="loading">Loading...</div>
    <div v-else>
      <!-- Content -->
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../services/api'

const title = ref('Example')
const loading = ref(false)
const data = ref([])

const loadData = async () => {
  loading.value = true
  try {
    const response = await api.get('/endpoint')
    data.value = response.data.data
  } catch (error) {
    console.error('Failed to load data:', error)
  } finally {
    loading.value = false
  }
}

onMounted(loadData)
</script>

<style scoped>
/* Component-specific styles */
</style>
```

**Naming Conventions:**
- Components: `PascalCase` (e.g., `UserList.vue`, `PatientForm.vue`)
- Variables: `camelCase` (e.g., `isLoading`, `userData`)
- Constants: `UPPER_SNAKE_CASE` (e.g., `API_BASE_URL`)
- Functions: `camelCase` (e.g., `loadUsers()`, `submitForm()`)

**File Organization:**
```
src/
├── views/          # Page components
├── components/     # Reusable components
├── stores/         # Pinia stores
├── services/       # API services
├── router/         # Router configuration
└── styles/         # Global styles
```

### SQL/Database

**Guidelines:**
- Use lowercase for table and column names
- Use meaningful names: `user_id` not `uid`
- Add timestamps: `created_at`, `updated_at`
- Document relationships in code comments
- Use constraints: NOT NULL, UNIQUE, FOREIGN KEY

```python
class User(db.Model):
    __tablename__ = 'users'
    
    user_id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), unique=True, nullable=False)
    full_name = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(50), default='receptionist')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    bookings = db.relationship('Booking', backref='doctor', lazy=True)
```

## Commit Guidelines

### Commit Message Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Type
- `feat:` - A new feature
- `fix:` - A bug fix
- `docs:` - Documentation changes
- `style:` - Code style changes (formatting, etc.)
- `refactor:` - Code refactoring without feature change
- `perf:` - Performance improvements
- `test:` - Adding or updating tests
- `chore:` - Maintenance tasks

### Examples

**Good:**
```
feat(doctor): Add ability to view patient medical history

- Fetch complete patient record with bookings, labs, and prescriptions
- Display in organized medical history section
- Add search functionality for quick patient lookup

Fixes #123
```

```
fix(pharmacy): Prevent double dispensing of prescriptions

- Check if prescription already dispensed before allowing action
- Add validation in dispense endpoint
- Show error message if already processed

Fixes #456
```

```
docs: Update API documentation with new endpoints

- Add pharmacy/prescriptions endpoints
- Add finance/reports endpoints
- Update authentication section
```

**Avoid:**
- ❌ `updated code`
- ❌ `fixed stuff`
- ❌ `WIP`
- ❌ Commit messages longer than 50 characters (subject line)

## Pull Request Process

### Before Submitting

1. **Test locally**
   ```bash
   # Backend tests
   python -m pytest tests/

   # Frontend tests
   npm run test
   ```

2. **Code quality**
   ```bash
   # Backend
   black app/ run.py
   flake8 app/ run.py

   # Frontend
   npm run lint
   ```

3. **Documentation**
   - Update README if adding features
   - Update API docs if changing endpoints
   - Add docstrings/comments
   - Update CHANGELOG.md

### PR Title and Description

**Title Format:**
```
[AREA] Brief description (50 chars max)
```

**Description Template:**
```markdown
## Description
Brief overview of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Performance improvement
- [ ] Breaking change

## Related Issues
Fixes #(issue number)
Related to #(issue number)

## Changes Made
- Bullet point 1
- Bullet point 2
- Bullet point 3

## Testing
- [ ] Manual testing completed
- [ ] Unit tests added/updated
- [ ] Integration tests added/updated

## Checklist
- [ ] Code follows style guidelines
- [ ] Documentation is updated
- [ ] No new warnings generated
- [ ] Tests pass locally
- [ ] Commits are clean and descriptive
```

### Review Process

1. **Automated Checks**
   - GitHub Actions runs tests
   - Code coverage checked
   - Linting performed

2. **Code Review**
   - At least 2 approvals required
   - Reviewers check logic, style, tests
   - Changes requested if needed

3. **Merge**
   - Squash and merge for clean history
   - Maintainer performs final merge

## Testing

### Backend Testing

```bash
# Create test file
touch tests/test_doctor_routes.py

# Write tests
import pytest
from app import create_app, db
from app.models import User, Patient

@pytest.fixture
def client():
    app = create_app({'TESTING': True})
    with app.app_context():
        db.create_all()
        yield app.test_client()
        db.session.remove()
        db.drop_all()

def test_list_patients(client):
    # Setup
    doctor = User(email='doctor@test.com', role='doctor')
    db.session.add(doctor)
    db.session.commit()
    
    # Test
    response = client.get(
        '/api/doctor/patients',
        headers={'Authorization': f'Bearer {get_token(doctor)}'}
    )
    
    # Assert
    assert response.status_code == 200
    assert response.json['success'] is True
```

### Frontend Testing

```bash
# Use Vitest for Vue 3
npm install --save-dev vitest @vue/test-utils

# Create test file
# tests/views/DoctorView.spec.js
import { describe, it, expect } from 'vitest'
import { mount } from '@vue/test-utils'
import DoctorView from '@/views/DoctorView.vue'

describe('DoctorView', () => {
  it('renders doctor dashboard', () => {
    const wrapper = mount(DoctorView)
    expect(wrapper.find('h1').text()).toContain('Doctor Dashboard')
  })
})
```

### Run Tests

```bash
# Backend
pytest

# Frontend
npm run test
```

## Documentation

### Code Documentation

- Add docstrings to all functions and classes
- Use clear, professional language
- Include parameters, return values, and exceptions
- Update docstrings when changing functionality

### External Documentation

- Update README.md with new features
- Update API_DOCUMENTATION.md for endpoint changes
- Update ARCHITECTURE.md if changing design
- Update FEATURES.md for new use cases
- Add CHANGELOG entry for significant changes

### Changelog Format

```markdown
## [1.2.0] - 2026-05-20

### Added
- New pharmacy inventory alerts
- Email notifications for appointments

### Fixed
- Prescription dispensing validation

### Changed
- Dashboard layout redesigned
- API response format updated
```

## Reporting Issues

### Bug Reports

Include:
- Clear title: "[BUG] Brief description"
- Steps to reproduce
- Expected behavior
- Actual behavior
- Screenshots/logs if applicable
- Environment (OS, Python/Node version)

**Template:**
```markdown
## Description
Clear description of the bug

## Steps to Reproduce
1. Step one
2. Step two
3. Step three

## Expected Behavior
What should happen

## Actual Behavior
What actually happens

## Environment
- OS: macOS/Windows/Linux
- Python: 3.10
- Node: 16.x
```

### Feature Requests

Include:
- Clear title: "[FEATURE] Brief description"
- Motivation and use case
- Proposed solution
- Alternative solutions considered

**Template:**
```markdown
## Description
Clear description of feature

## Use Case
Why is this needed?

## Proposed Solution
How should this be implemented?

## Alternative Solutions
Other approaches considered
```

## Community

- 💬 **Discussions** - GitHub Discussions for ideas
- 📧 **Email** - support@hospitalsystem.dev
- 🐛 **Issues** - GitHub Issues for bugs and features
- 📚 **Docs** - Review documentation for guidance

## Attribution

Contributors will be credited in:
- GitHub contributor list
- CONTRIBUTORS.md file
- Release notes

## Questions?

Feel free to open an issue with the "question" label or reach out to the maintainers.

---

**Thank you for contributing! Your efforts help improve healthcare delivery. 🏥❤️**

Last Updated: May 2026
