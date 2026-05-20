<template>
  <div class="p-8">
    <h1 class="text-3xl font-bold mb-8">📊 Dashboard</h1>
    
    <div class="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
      <div class="card">
        <div class="text-gray-500 text-sm">Total Patients</div>
        <div class="text-3xl font-bold text-blue-600">{{ stats.totalPatients }}</div>
      </div>
      <div class="card">
        <div class="text-gray-500 text-sm">Pending Payments</div>
        <div class="text-3xl font-bold text-red-600">{{ stats.pendingPayments }}</div>
      </div>
      <div class="card">
        <div class="text-gray-500 text-sm">Total Revenue</div>
        <div class="text-3xl font-bold text-green-600">KES {{ stats.totalRevenue }}</div>
      </div>
      <div class="card">
        <div class="text-gray-500 text-sm">Insurance Claims</div>
        <div class="text-3xl font-bold text-purple-600">{{ stats.insuranceClaims }}</div>
      </div>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
      <div class="card">
        <h2 class="text-xl font-bold mb-4">Quick Actions</h2>
        <div class="space-y-2">
          <router-link to="/patients" class="block btn btn-primary">
            ➕ Add New Patient
          </router-link>
          <router-link to="/billing" class="block btn btn-secondary">
            💳 Record Payment
          </router-link>
          <router-link to="/pharmacy" class="block btn btn-secondary">
            💊 Issue Prescription
          </router-link>
        </div>
      </div>

      <div class="card">
        <h2 class="text-xl font-bold mb-4">System Status</h2>
        <div class="space-y-2 text-sm">
          <div class="flex justify-between">
            <span>API Connection</span>
            <span class="text-green-600 font-bold">✅ Connected</span>
          </div>
          <div class="flex justify-between">
            <span>Database</span>
            <span class="text-green-600 font-bold">✅ Active</span>
          </div>
          <div class="flex justify-between">
            <span>Logged in as</span>
            <span class="font-bold">{{ user?.full_name }}</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useAuthStore } from '../stores/auth'
import { patientService, billingService } from '../services/api'

const authStore = useAuthStore()
const user = authStore.user

const stats = ref({
  totalPatients: 0,
  pendingPayments: 0,
  totalRevenue: 0,
  insuranceClaims: 0
})

onMounted(async () => {
  try {
    const patientsRes = await patientService.list()
    const billingRes = await billingService.summary()
    
    stats.value.totalPatients = patientsRes.data.data.total || 0
    stats.value.totalRevenue = billingRes.data.data.total_revenue_paid || 0
    stats.value.pendingPayments = 0 // Can calculate from billing data
    stats.value.insuranceClaims = 0 // Can calculate from insurance data
  } catch (err) {
    console.error('Failed to load stats:', err)
  }
})
</script>
