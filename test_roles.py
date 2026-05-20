#!/usr/bin/env python3
import requests
import json

# Test login with each role
credentials = [
    ('doctor@hospital.com', 'Doctor'),
    ('nurse@hospital.com', 'Nurse'),
    ('pharmacist@hospital.com', 'Pharmacist'),
    ('finance@hospital.com', 'Finance'),
    ('receptionist@hospital.com', 'Receptionist')
]

print("Testing Multi-Role Access\n" + "="*50)

for email, role in credentials:
    response = requests.post('http://localhost:5000/api/auth/login', json={
        'email': email,
        'password': 'password123'
    })
    if response.status_code == 200:
        user_data = response.json().get('data', {})
        user_role = user_data.get('role')
        print(f'✅ {role:15} | {email:25} | role={user_role}')
    else:
        print(f'❌ {role:15} | {email:25} | Error {response.status_code}')
