<template>
  <div class="p-8">
    <h1 class="text-3xl font-bold mb-8">💊 Pharmacy & Prescriptions</h1>
    
    <div v-if="loading" class="text-center py-8">
      <p class="text-gray-600">Loading prescriptions...</p>
    </div>

    <div v-else class="grid gap-4">
      <div v-for="prescription in prescriptions" :key="prescription.prescription_id" class="card">
        <div class="grid grid-cols-2 gap-4">
          <div>
            <p class="text-gray-600 text-sm">Patient ID</p>
            <p class="font-bold">{{ prescription.patient_id }}</p>
          </div>
          <div>
            <p class="text-gray-600 text-sm">Drug Name</p>
            <p class="font-bold">{{ prescription.drug_name }}</p>
          </div>
          <div>
            <p class="text-gray-600 text-sm">Dose</p>
            <p class="font-bold">{{ prescription.dose }}</p>
          </div>
          <div>
            <p class="text-gray-600 text-sm">Staff ID</p>
            <p class="font-bold">{{ prescription.staff_id }}</p>
          </div>
        </div>
      </div>

      <div v-if="prescriptions.length === 0" class="text-center py-8">
        <p class="text-gray-600">No prescriptions found</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { pharmacyService } from '../services/api'

const prescriptions = ref([])
const loading = ref(false)

const loadPrescriptions = async () => {
  loading.value = true
  try {
    const res = await pharmacyService.list()
    prescriptions.value = res.data.data.data || []
  } catch (err) {
    console.error('Failed to load prescriptions:', err)
  } finally {
    loading.value = false
  }
}

onMounted(loadPrescriptions)
</script>
