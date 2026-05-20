<template>
  <div class="space-y-6">
    <h1 class="text-3xl font-bold text-gray-800">💊 Prescriptions</h1>
    <div class="bg-white rounded-lg shadow p-6">
      <p class="text-gray-600">Pending prescriptions to dispense...</p>
      <div v-if="prescriptions.length === 0" class="text-center py-8">
        No pending prescriptions
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../services/api'

const prescriptions = ref([])

onMounted(async () => {
  try {
    const res = await api.get('/pharmacy/prescriptions')
    prescriptions.value = res.data.data.data || []
  } catch (error) {
    console.error('Error:', error)
  }
})
</script>