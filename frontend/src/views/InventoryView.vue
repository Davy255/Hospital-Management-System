<template>
  <div class="space-y-6">
    <h1 class="text-3xl font-bold text-gray-800">📦 Drug Inventory</h1>
    <div class="bg-white rounded-lg shadow p-6">
      <p class="text-gray-600">Manage drug inventory and stock levels...</p>
      <div v-if="drugs.length === 0" class="text-center py-8">
        No drugs in inventory
      </div>
      <div v-else class="overflow-x-auto">
        <table class="w-full text-sm">
          <thead class="bg-gray-50">
            <tr>
              <th class="px-4 py-2 text-left">Drug Name</th>
              <th class="px-4 py-2 text-left">Quantity</th>
              <th class="px-4 py-2 text-left">Expiry</th>
            </tr>
          </thead>
          <tbody class="divide-y">
            <tr v-for="drug in drugs" :key="drug.drug_id">
              <td class="px-4 py-2">{{ drug.drug_name }}</td>
              <td class="px-4 py-2">{{ drug.quantity }}</td>
              <td class="px-4 py-2">{{ drug.expiry_date }}</td>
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

const drugs = ref([])

onMounted(async () => {
  try {
    const res = await api.get('/pharmacy/inventory')
    drugs.value = res.data.data.data || []
  } catch (error) {
    console.error('Error:', error)
  }
})
</script>