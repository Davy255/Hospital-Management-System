<template>
  <div class="p-8">
    <div class="flex justify-between items-center mb-8">
      <h1 class="text-3xl font-bold">👥 Patients</h1>
      <button @click="showAddForm = true" class="btn btn-primary">
        ➕ Add Patient
      </button>
    </div>

    <div v-if="loading" class="text-center py-8">
      <p class="text-gray-600">Loading patients...</p>
    </div>

    <div v-else class="grid gap-4">
      <div v-for="patient in patients" :key="patient.patient_id" class="card">
        <div class="flex justify-between items-start">
          <div>
            <h3 class="text-lg font-bold">{{ patient.first_name }} {{ patient.last_name }}</h3>
            <p class="text-gray-600">ID: {{ patient.patient_id }}</p>
            <p class="text-gray-600">Age: {{ patient.age }} | Contact: {{ patient.contact }}</p>
          </div>
          <button @click="viewDetails(patient)" class="btn btn-secondary">
            View Details
          </button>
        </div>
      </div>
    </div>

    <!-- Add Patient Modal -->
    <div v-if="showAddForm" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
      <div class="bg-white p-8 rounded-lg max-w-md w-full">
        <h2 class="text-2xl font-bold mb-4">Add New Patient</h2>
        
        <form @submit.prevent="addPatient" class="space-y-4">
          <input v-model="newPatient.first_name" type="text" placeholder="First Name" class="input" required>
          <input v-model="newPatient.last_name" type="text" placeholder="Last Name" class="input" required>
          <input v-model.number="newPatient.age" type="number" placeholder="Age" class="input">
          <input v-model="newPatient.gender" type="text" placeholder="Gender" class="input">
          <input v-model="newPatient.contact" type="text" placeholder="Contact" class="input">
          
          <div class="flex gap-4">
            <button type="submit" class="btn btn-primary flex-1">Save</button>
            <button type="button" @click="showAddForm = false" class="btn btn-secondary flex-1">Cancel</button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { patientService } from '../services/api'

const patients = ref([])
const loading = ref(false)
const showAddForm = ref(false)
const newPatient = ref({
  first_name: '',
  last_name: '',
  age: '',
  gender: '',
  contact: ''
})

const loadPatients = async () => {
  loading.value = true
  try {
    const res = await patientService.list()
    patients.value = res.data.data.data || []
  } catch (err) {
    console.error('Failed to load patients:', err)
  } finally {
    loading.value = false
  }
}

const addPatient = async () => {
  try {
    await patientService.create(newPatient.value)
    showAddForm.value = false
    newPatient.value = { first_name: '', last_name: '', age: '', gender: '', contact: '' }
    loadPatients()
  } catch (err) {
    console.error('Failed to add patient:', err)
  }
}

const viewDetails = (patient) => {
  alert(`Patient: ${patient.first_name} ${patient.last_name}\nAge: ${patient.age}\nContact: ${patient.contact}`)
}

onMounted(loadPatients)
</script>
