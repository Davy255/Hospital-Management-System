<template>
  <div class="p-8">
    <h1 class="text-3xl font-bold mb-8">💳 Billing & Payments</h1>
    
    <div v-if="loading" class="text-center py-8">
      <p class="text-gray-600">Loading billing data...</p>
    </div>

    <div v-else>
      <div class="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
        <div class="card">
          <div class="text-gray-500 text-sm">Total Revenue (Paid)</div>
          <div class="text-3xl font-bold text-green-600">KES {{ summary.total_revenue_paid || 0 }}</div>
        </div>
      </div>

      <div class="card">
        <h2 class="text-xl font-bold mb-4">Payment Records</h2>
        <table class="w-full">
          <thead class="bg-gray-100">
            <tr>
              <th class="px-4 py-2 text-left">Patient ID</th>
              <th class="px-4 py-2 text-left">Amount</th>
              <th class="px-4 py-2 text-left">Status</th>
              <th class="px-4 py-2 text-left">Method</th>
              <th class="px-4 py-2 text-left">Date</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="payment in payments" :key="payment.payment_id" class="border-b">
              <td class="px-4 py-2">{{ payment.patient_id }}</td>
              <td class="px-4 py-2">KES {{ payment.amount }}</td>
              <td class="px-4 py-2">
                <span :class="getStatusClass(payment.status)">
                  {{ payment.status }}
                </span>
              </td>
              <td class="px-4 py-2">{{ payment.payment_method }}</td>
              <td class="px-4 py-2">{{ payment.payment_date }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { billingService } from '../services/api'

const payments = ref([])
const loading = ref(false)
const summary = ref({})

const loadBilling = async () => {
  loading.value = true
  try {
    const res = await billingService.list()
    const summaryRes = await billingService.summary()
    
    payments.value = res.data.data.data || []
    summary.value = summaryRes.data.data || {}
  } catch (err) {
    console.error('Failed to load billing:', err)
  } finally {
    loading.value = false
  }
}

const getStatusClass = (status) => {
  const classes = {
    'PAID': 'bg-green-100 text-green-800 px-2 py-1 rounded',
    'PENDING': 'bg-yellow-100 text-yellow-800 px-2 py-1 rounded',
    'PARTIAL': 'bg-blue-100 text-blue-800 px-2 py-1 rounded',
    'WAIVED': 'bg-gray-100 text-gray-800 px-2 py-1 rounded'
  }
  return classes[status] || 'px-2 py-1 rounded'
}

onMounted(loadBilling)
</script>
