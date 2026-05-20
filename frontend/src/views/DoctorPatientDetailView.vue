<template>
  <div class="space-y-6">
    <router-link to="/doctor/patients" class="text-blue-600 hover:underline">← Back to Patients</router-link>
    <h1 class="text-3xl font-bold text-gray-800">Patient Details</h1>
    <div class="bg-white rounded-lg shadow p-6">
      <p class="text-gray-600">Patient medical history and records...</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import api from '../services/api'

const route = useRoute()
const patientId = route.params.id
const patient = ref(null)

onMounted(async () => {
  try {
    const res = await api.get(`/doctor/patients/${patientId}`)
    patient.value = res.data.data
  } catch (error) {
    console.error('Error:', error)
  }
})
</script>