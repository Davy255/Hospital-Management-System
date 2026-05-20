<template>
  <div class="space-y-6">
    <h1 class="text-3xl font-bold text-gray-800">📋 Patients with Outstanding Debt</h1>
    <div class="bg-white rounded-lg shadow p-6">
      <p class="text-gray-600 mb-4">Patients with pending payments...</p>
      <div v-if="debtors.length === 0" class="text-center py-8">
        No outstanding debts
      </div>
      <div v-else class="overflow-x-auto">
        <table class="w-full text-sm">
          <thead class="bg-gray-50">
            <tr>
              <th class="px-4 py-2 text-left">Patient</th>
              <th class="px-4 py-2 text-right">Pending Amount</th>
              <th class="px-4 py-2 text-left">Contact</th>
            </tr>
          </thead>
          <tbody class="divide-y">
            <tr v-for="debtor in debtors" :key="debtor.patient_id">
              <td class="px-4 py-2">{{ debtor.first_name }} {{ debtor.last_name }}</td>
              <td class="px-4 py-2 text-right font-semibold">KES {{ debtor.pending_amount }}</td>
              <td class="px-4 py-2">{{ debtor.contact }}</td>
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

const debtors = ref([])

onMounted(async () => {
  try {
    const res = await api.get('/finance/patients/debt')
    debtors.value = res.data.data.data || []
  } catch (error) {
    console.error('Error:', error)
  }
})
</script>