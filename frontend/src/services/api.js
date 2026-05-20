import axios from 'axios'

const API_BASE_URL = 'http://localhost:5000/api'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json'
  }
})

// Add token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

export const authService = {
  login: (email, password) => api.post('/auth/login', { email, password }),
  register: (data) => api.post('/auth/register', data),
  getProfile: () => api.get('/auth/me')
}

export const patientService = {
  list: (page = 1) => api.get('/patients/', { params: { page } }),
  get: (id) => api.get(`/patients/${id}`),
  create: (data) => api.post('/patients/', data),
  update: (id, data) => api.put(`/patients/${id}`, data),
  delete: (id) => api.delete(`/patients/${id}`),
  summary: (id) => api.get(`/patients/${id}/summary`)
}

export const billingService = {
  list: (page = 1, patientId = null) => api.get('/billing/', { params: { page, patient_id: patientId } }),
  get: (id) => api.get(`/billing/${id}`),
  create: (data) => api.post('/billing/', data),
  update: (id, data) => api.put(`/billing/${id}`, data),
  delete: (id) => api.delete(`/billing/${id}`),
  summary: () => api.get('/billing/summary')
}

export const pharmacyService = {
  list: (page = 1) => api.get('/pharmacy/', { params: { page } }),
  get: (id) => api.get(`/pharmacy/${id}`),
  create: (data) => api.post('/pharmacy/', data),
  update: (id, data) => api.put(`/pharmacy/${id}`, data),
  delete: (id) => api.delete(`/pharmacy/${id}`)
}

export const shaService = {
  list: (page = 1) => api.get('/sha/', { params: { page } }),
  get: (id) => api.get(`/sha/${id}`),
  create: (data) => api.post('/sha/', data),
  update: (id, data) => api.put(`/sha/${id}`, data),
  delete: (id) => api.delete(`/sha/${id}`)
}

export default api
