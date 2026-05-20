# Hospital Management System - Frontend

A modern Vue.js 3 + Tailwind CSS frontend for the Hospital Management System API.

## Features

- 🔐 User Authentication (JWT)
- 📊 Dashboard with statistics
- 👥 Patient Management
- 💳 Billing & Payments
- 💊 Pharmacy & Prescriptions
- 🛡️ Insurance Claims Management

## Prerequisites

- Node.js 16+ 
- npm or yarn

## Installation

```bash
# Install dependencies
npm install

# Start development server
npm run dev

# Build for production
npm run build
```

## Environment

The frontend connects to the Flask API at `http://localhost:5000/api`

Ensure the backend is running before starting the frontend.

## Demo Credentials

- **Email**: doctor@hospital.com
- **Password**: password123

## API Integration

All API calls are made through the `services/api.js` module which handles:
- Base URL configuration
- JWT token injection
- Request/response interceptors
- Error handling

## Project Structure

```
frontend/
├── src/
│   ├── components/       # Reusable components
│   ├── views/           # Page components
│   ├── services/        # API services
│   ├── stores/          # Pinia state management
│   ├── router/          # Vue Router configuration
│   ├── App.vue          # Root component
│   ├── main.js          # Application entry point
│   └── styles.css       # Global styles with Tailwind
├── public/              # Static assets
├── index.html           # HTML entry point
├── package.json         # Dependencies
├── vite.config.js       # Vite configuration
└── tailwind.config.js   # Tailwind CSS configuration
```

## Ports

- Frontend: http://localhost:3000
- Backend API: http://localhost:5000

## Technologies Used

- **Vue.js 3** - Progressive JavaScript framework
- **Vite** - Next generation frontend tooling
- **Tailwind CSS** - Utility-first CSS framework
- **Pinia** - State management
- **Vue Router** - Client-side routing
- **Axios** - HTTP client
