import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('../views/LoginView.vue')
  },
  {
    path: '/dashboard',
    name: 'Dashboard',
    component: () => import('../views/DashboardView.vue'),
    meta: { requiresAuth: true, roles: ['doctor', 'nurse', 'pharmacist', 'finance', 'receptionist'] }
  },
  // ─── Receptionist Routes ────
  {
    path: '/receptionist',
    name: 'ReceptionistDashboard',
    component: () => import('../views/ReceptionistView.vue'),
    meta: { requiresAuth: true, roles: ['receptionist'] }
  },
  {
    path: '/appointments',
    name: 'Appointments',
    component: () => import('../views/AppointmentsView.vue'),
    meta: { requiresAuth: true, roles: ['receptionist', 'doctor'] }
  },
  {
    path: '/patients',
    name: 'Patients',
    component: () => import('../views/PatientsView.vue'),
    meta: { requiresAuth: true, roles: ['doctor', 'receptionist'] }
  },
  // ─── Doctor Routes ────
  {
    path: '/doctor',
    name: 'DoctorDashboard',
    component: () => import('../views/DoctorView.vue'),
    meta: { requiresAuth: true, roles: ['doctor'] }
  },
  {
    path: '/doctor/patients',
    name: 'DoctorPatients',
    component: () => import('../views/DoctorPatientsView.vue'),
    meta: { requiresAuth: true, roles: ['doctor'] }
  },
  {
    path: '/doctor/schedule',
    name: 'DoctorSchedule',
    component: () => import('../views/DoctorScheduleView.vue'),
    meta: { requiresAuth: true, roles: ['doctor'] }
  },
  {
    path: '/doctor/patients/:id',
    name: 'DoctorPatientDetail',
    component: () => import('../views/DoctorPatientDetailView.vue'),
    meta: { requiresAuth: true, roles: ['doctor'] }
  },
  // ─── Pharmacy Routes ────
  {
    path: '/pharmacy-role',
    name: 'PharmacyDashboard',
    component: () => import('../views/PharmacyView.vue'),
    meta: { requiresAuth: true, roles: ['pharmacist'] }
  },
  {
    path: '/pharmacy-role/prescriptions',
    name: 'Prescriptions',
    component: () => import('../views/PrescriptionsView.vue'),
    meta: { requiresAuth: true, roles: ['pharmacist'] }
  },
  {
    path: '/pharmacy-role/inventory',
    name: 'Inventory',
    component: () => import('../views/InventoryView.vue'),
    meta: { requiresAuth: true, roles: ['pharmacist'] }
  },
  // ─── Finance Routes ────
  {
    path: '/finance',
    name: 'FinanceDashboard',
    component: () => import('../views/FinanceView.vue'),
    meta: { requiresAuth: true, roles: ['finance'] }
  },
  {
    path: '/finance/payments',
    name: 'Payments',
    component: () => import('../views/PaymentsView.vue'),
    meta: { requiresAuth: true, roles: ['finance'] }
  },
  {
    path: '/finance/reports',
    name: 'Reports',
    component: () => import('../views/ReportsView.vue'),
    meta: { requiresAuth: true, roles: ['finance'] }
  },
  {
    path: '/finance/debtors',
    name: 'Debtors',
    component: () => import('../views/DebtorsView.vue'),
    meta: { requiresAuth: true, roles: ['finance'] }
  },
  // ─── Shared Routes ────
  {
    path: '/billing',
    name: 'Billing',
    component: () => import('../views/BillingView.vue'),
    meta: { requiresAuth: true, roles: ['finance', 'doctor', 'receptionist'] }
  },
  {
    path: '/pharmacy',
    name: 'PharmacyView',
    component: () => import('../views/PharmacyView.vue'),
    meta: { requiresAuth: true, roles: ['doctor', 'pharmacist'] }
  },
  {
    path: '/insurance',
    name: 'Insurance',
    component: () => import('../views/InsuranceView.vue'),
    meta: { requiresAuth: true }
  },
  {
    path: '/',
    redirect: '/dashboard'
  },
  {
    path: '/:pathMatch(.*)*',
    name: 'NotFound',
    component: () => import('../views/NotFoundView.vue')
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach((to, from, next) => {
  const authStore = useAuthStore()
  
  // If route requires auth and user is not authenticated
  if (to.meta.requiresAuth && !authStore.isAuthenticated) {
    next('/login')
    return
  }
  
  // If user is authenticated but trying to access login page
  if (to.path === '/login' && authStore.isAuthenticated) {
    next('/dashboard')
    return
  }
  
  // Check role-based access
  if (to.meta.requiresAuth && to.meta.roles) {
    if (!authStore.hasRole(to.meta.roles)) {
      next('/dashboard')  // Redirect to dashboard if role not allowed
      return
    }
  }
  
  next()
})

export default router
