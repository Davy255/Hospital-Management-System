<template>
  <div class="space-y-6">
    <h1 class="text-3xl font-bold text-gray-800">💰 Finance Dashboard</h1>

    <!-- Revenue Summary -->
    <div class="grid grid-cols-1 md:grid-cols-4 gap-4">
      <div class="bg-green-100 rounded-lg p-6">
        <div class="text-gray-600 text-sm">Total Revenue</div>
        <div class="text-3xl font-bold text-green-600">KES {{ totalRevenue.toLocaleString() }}</div>
      </div>
      <div class="bg-yellow-100 rounded-lg p-6">
        <div class="text-gray-600 text-sm">Pending Payments</div>
        <div class="text-3xl font-bold text-yellow-600">KES {{ pendingAmount.toLocaleString() }}</div>
      </div>
      <div class="bg-blue-100 rounded-lg p-6">
        <div class="text-gray-600 text-sm">Total Transactions</div>
        <div class="text-3xl font-bold text-blue-600">{{ paymentCount }}</div>
      </div>
      <div class="bg-purple-100 rounded-lg p-6">
        <div class="text-gray-600 text-sm">Insurance Claims Approved</div>
        <div class="text-3xl font-bold text-purple-600">KES {{ approvedClaims.toLocaleString() }}</div>
      </div>
    </div>

    <!-- Quick Actions -->
    <div class="bg-white rounded-lg shadow p-6">
      <h2 class="text-xl font-bold mb-4">Quick Actions</h2>
      <div class="grid grid-cols-1 md:grid-cols-4 gap-4">
        <router-link to="/finance/payments" class="btn btn-primary text-center">
          💳 View Payments
        </router-link>
        <router-link to="/finance/debtors" class="btn btn-primary text-center">
          📊 Debtors List
        </router-link>
        <router-link to="/finance/reports" class="btn btn-primary text-center">
          📈 Reports
        </router-link>
        <button @click="recordPayment" class="btn btn-success text-center">
          ➕ Record Payment
        </button>
      </div>
    </div>

    <!-- Recent Transactions -->
    <div class="bg-white rounded-lg shadow p-6">
      <h2 class="text-xl font-bold mb-4">Recent Transactions</h2>
      <div v-if="recentPayments.length === 0" class="text-center text-gray-500 py-8">
        No transactions yet
      </div>
      <div v-else class="overflow-x-auto">
        <table class="w-full text-sm">
          <thead class="bg-gray-50">
            <tr>
              <th class="px-4 py-2 text-left">Date</th>
              <th class="px-4 py-2 text-left">Patient</th>
              <th class="px-4 py-2 text-right">Amount</th>
              <th class="px-4 py-2 text-left">Method</th>
              <th class="px-4 py-2 text-left">Status</th>
            </tr>
          </thead>
          <tbody class="divide-y">
            <tr v-for="payment in recentPayments" :key="payment.payment_id">
              <td class="px-4 py-2">{{ payment.payment_date }}</td>
              <td class="px-4 py-2">{{ getPatientName(payment.patient_id) }}</td>
              <td class="px-4 py-2 text-right font-semibold">KES {{ payment.amount.toLocaleString() }}</td>
              <td class="px-4 py-2">{{ payment.payment_method }}</td>
              <td class="px-4 py-2">
                <span :class="[
                  'px-2 py-1 rounded text-xs',
                  payment.status === 'COMPLETED' ? 'bg-green-100 text-green-800' : 'bg-yellow-100 text-yellow-800'
                ]">
                  {{ payment.status }}
                </span>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../services/api'

const totalRevenue = ref(0)
const pendingAmount = ref(0)
const paymentCount = ref(0)
const approvedClaims = ref(0)
const recentPayments = ref([])
const patients = ref([])

const getPatientName = (patientId) => {
  const patient = patients.value.find(p => p.patient_id === patientId)
  return patient ? `${patient.first_name} ${patient.last_name}` : 'Unknown'
}

const recordPayment = () => {
  alert('Payment recording feature coming soon!')
}

onMounted(async () => {
  try {
    // Load finance summary
    const summaryRes = await api.get('/finance/summary')
    const summary = summaryRes.data.data
    totalRevenue.value = summary.total_revenue || 0
    pendingAmount.value = summary.pending_amount || 0
    paymentCount.value = summary.payment_count || 0
    approvedClaims.value = summary.approved_insurance_claims || 0

    // Load recent payments
    const paymentsRes = await api.get('/finance/payments?page=1')
    recentPayments.value = (paymentsRes.data.data.data || []).slice(0, 5)

    // Load patients for lookup
    const patientsRes = await api.get('/patients/')
    patients.value = patientsRes.data.data.data || []
  } catch (error) {
    console.error('Error loading finance dashboard:', error)
  }
})
</script>
