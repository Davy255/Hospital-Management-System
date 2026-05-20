<template>
  <div class="min-h-screen bg-gray-50">
    <!-- Navigation -->
    <nav class="bg-white shadow-sm">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex justify-between items-center h-16">
          <div class="flex items-center">
            <h1 class="text-2xl font-bold text-blue-600">🏥 Hospital MS</h1>
          </div>
          <div class="flex items-center gap-4">
            <span v-if="authStore.user" class="text-gray-700">
              {{ authStore.user.full_name }}
            </span>
            <router-link 
              v-if="!authStore.isAuthenticated" 
              to="/login" 
              class="btn btn-primary"
            >
              Login
            </router-link>
            <button 
              v-else 
              @click="logout" 
              class="btn btn-secondary"
            >
              Logout
            </button>
          </div>
        </div>
      </div>
    </nav>

    <!-- Sidebar + Main -->
    <div class="flex">
      <!-- Sidebar -->
      <div v-if="authStore.isAuthenticated" class="w-64 bg-white shadow-sm min-h-screen">
        <nav class="p-6 space-y-2">
          <!-- Common Routes -->
          <router-link 
            to="/dashboard" 
            class="block px-4 py-2 rounded-lg hover:bg-gray-100 transition"
          >
            📊 Dashboard
          </router-link>

          <!-- Receptionist Routes -->
          <template v-if="authStore.hasRole('receptionist')">
            <router-link to="/appointments" class="block px-4 py-2 rounded-lg hover:bg-gray-100 transition">
              📅 Appointments
            </router-link>
            <router-link to="/patients" class="block px-4 py-2 rounded-lg hover:bg-gray-100 transition">
              👥 Register Patient
            </router-link>
          </template>

          <!-- Doctor Routes -->
          <template v-if="authStore.hasRole('doctor')">
            <router-link to="/doctor" class="block px-4 py-2 rounded-lg hover:bg-gray-100 transition">
              👨‍⚕️ Doctor Dashboard
            </router-link>
            <router-link to="/doctor/patients" class="block px-4 py-2 rounded-lg hover:bg-gray-100 transition">
              👥 My Patients
            </router-link>
            <router-link to="/doctor/schedule" class="block px-4 py-2 rounded-lg hover:bg-gray-100 transition">
              📅 Schedule
            </router-link>
            <router-link to="/appointments" class="block px-4 py-2 rounded-lg hover:bg-gray-100 transition">
              🔔 Appointments
            </router-link>
          </template>

          <!-- Pharmacist Routes -->
          <template v-if="authStore.hasRole('pharmacist')">
            <router-link to="/pharmacy-role" class="block px-4 py-2 rounded-lg hover:bg-gray-100 transition">
              💊 Pharmacy
            </router-link>
            <router-link to="/pharmacy-role/prescriptions" class="block px-4 py-2 rounded-lg hover:bg-gray-100 transition">
              📋 Prescriptions
            </router-link>
            <router-link to="/pharmacy-role/inventory" class="block px-4 py-2 rounded-lg hover:bg-gray-100 transition">
              📦 Inventory
            </router-link>
          </template>

          <!-- Finance Routes -->
          <template v-if="authStore.hasRole('finance')">
            <router-link to="/finance" class="block px-4 py-2 rounded-lg hover:bg-gray-100 transition">
              💰 Finance
            </router-link>
            <router-link to="/finance/payments" class="block px-4 py-2 rounded-lg hover:bg-gray-100 transition">
              💳 Payments
            </router-link>
            <router-link to="/finance/debtors" class="block px-4 py-2 rounded-lg hover:bg-gray-100 transition">
              📊 Debtors
            </router-link>
            <router-link to="/finance/reports" class="block px-4 py-2 rounded-lg hover:bg-gray-100 transition">
              📈 Reports
            </router-link>
          </template>

          <!-- Shared Routes -->
          <router-link 
            to="/billing" 
            class="block px-4 py-2 rounded-lg hover:bg-gray-100 transition"
          >
            💳 Billing
          </router-link>
          <router-link 
            to="/insurance" 
            class="block px-4 py-2 rounded-lg hover:bg-gray-100 transition"
          >
            🛡️ Insurance
          </router-link>

          <!-- User Role Badge -->
          <div class="mt-6 pt-6 border-t">
            <div class="text-xs text-gray-500 uppercase font-semibold">Current Role</div>
            <div class="mt-2 px-3 py-2 bg-blue-100 rounded text-sm font-semibold text-blue-800">
              {{ authStore.userRole ? authStore.userRole.charAt(0).toUpperCase() + authStore.userRole.slice(1) : 'User' }}
            </div>
          </div>
        </nav>
      </div>

      <!-- Main Content -->
      <div class="flex-1">
        <router-view />
      </div>
    </div>
  </div>
</template>

<script setup>
import { useAuthStore } from './stores/auth'
import { useRouter } from 'vue-router'

const authStore = useAuthStore()
const router = useRouter()

const logout = () => {
  authStore.logout()
  router.push('/login')
}
</script>
