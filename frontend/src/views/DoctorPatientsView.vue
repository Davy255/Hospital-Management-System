<template>
  <div class="space-y-6">
    <h1 class="text-3xl font-bold text-gray-800">👥 Doctor's Patients</h1>
    
    <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
      <input v-model="searchQuery" type="text" placeholder="Search patients..." class="input md:col-span-2">
      <button @click="refreshPatients" class="btn btn-primary">🔄 Refresh</button>
    </div>

    <div class="bg-white rounded-lg shadow overflow-hidden">
      <table class="w-full">
        <thead class="bg-gray-100">
          <tr>
            <th class="px-6 py-3 text-left">Name</th>
            <th class="px-6 py-3 text-left">Age</th>
            <th class="px-6 py-3 text-left">Contact</th>
            <th class="px-6 py-3 text-left">Actions</th>
          </tr>
        </thead>
        <tbody class="divide-y">
          <tr v-for="patient in filteredPatients" :key="patient.patient_id" class="hover:bg-gray-50">
            <td class="px-6 py-4">{{ patient.first_name }} {{ patient.last_name }}</td>
            <td class="px-6 py-4">{{ patient.age || 'N/A' }}</td>
            <td class="px-6 py-4">{{ patient.contact || 'N/A' }}</td>
            <td class="px-6 py-4">
              <router-link :to="`/doctor/patients/${patient.patient_id}`" class="text-blue-600 hover:underline">
                View Details
              </router-link>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import api from '../services/api'

const patients = ref([])
const searchQuery = ref('')

const filteredPatients = computed(() => {
  return patients.value.filter(p =>
    `${p.first_name} ${p.last_name}`.toLowerCase().includes(searchQuery.value.toLowerCase())
  )
})

const refreshPatients = async () => {
  try {
    const res = await api.get('/doctor/patients')
    patients.value = res.data.data.data || []
  } catch (error) {
    console.error('Error loading patients:', error)
  }
}

onMounted(refreshPatients)
</script>
