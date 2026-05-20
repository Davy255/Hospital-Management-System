<template>
  <div class="space-y-6">
    <h1 class="text-3xl font-bold text-gray-800">💳 Payments</h1>
    <button @click="recordNewPayment" class="btn btn-primary">➕ Record Payment</button>
    <div class="bg-white rounded-lg shadow p-6">
      <p class="text-gray-600 mb-4">All payment transactions...</p>
      <div v-if="payments.length === 0" class="text-center py-8">
        No payments recorded
      </div>
      <div v-else class="overflow-x-auto">
        <table class="w-full text-sm">
          <thead class="bg-gray-50">
            <tr>
              <th class="px-4 py-2 text-left">Date</th>
              <th class="px-4 py-2 text-left">Patient</th>
              <th class="px-4 py-2 text-right">Amount</th>
              <th class="px-4 py-2 text-left">Method</th>
            </tr>
          </thead>
          <tbody class="divide-y">
            <tr v-for="payment in payments" :key="payment.payment_id">
              <td class="px-4 py-2">{{ payment.payment_date }}</td>
              <td class="px-4 py-2">Patient {{ payment.patient_id }}</td>
              <td class="px-4 py-2 text-right">{{ payment.amount }}</td>
              <td class="px-4 py-2">{{ payment.payment_method }}</td>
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

const payments = ref([])

const recordNewPayment = () => {
  alert('Payment recording feature coming soon')
}

onMounted(async () => {
  try {
    const res = await api.get('/finance/payments')
    payments.value = res.data.data.data || []
  } catch (error) {
    console.error('Error:', error)
  }
})
</script>