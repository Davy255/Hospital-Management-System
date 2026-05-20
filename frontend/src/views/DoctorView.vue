<template>
  <div class="space-y-6">
    <h1 class="text-3xl font-bold text-gray-800">👨‍⚕️ Doctor Dashboard</h1>

    <!-- Quick Stats -->
    <div class="grid grid-cols-1 md:grid-cols-4 gap-4">
      <div class="bg-blue-100 rounded-lg p-6">
        <div class="text-gray-600 text-sm">Today's Appointments</div>
        <div class="text-3xl font-bold text-blue-600">{{ todaysAppointments }}</div>
      </div>
      <div class="bg-green-100 rounded-lg p-6">
        <div class="text-gray-600 text-sm">Patients</div>
        <div class="text-3xl font-bold text-green-600">{{ totalPatients }}</div>
      </div>
      <div class="bg-purple-100 rounded-lg p-6">
        <div class="text-gray-600 text-sm">Lab Reports</div>
        <div class="text-3xl font-bold text-purple-600">{{ labReports }}</div>
      </div>
      <div class="bg-orange-100 rounded-lg p-6">
        <div class="text-gray-600 text-sm">Prescriptions</div>
        <div class="text-3xl font-bold text-orange-600">{{ prescriptions }}</div>
      </div>
    </div>

    <!-- Quick Actions -->
    <div class="bg-white rounded-lg shadow p-6">
      <h2 class="text-xl font-bold mb-4">Quick Actions</h2>
      <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
        <router-link to="/doctor/schedule" class="btn btn-primary text-center">
          📅 View Schedule
        </router-link>
        <router-link to="/doctor/patients" class="btn btn-primary text-center">
          👥 View Patients
        </router-link>
        <router-link to="/appointments" class="btn btn-primary text-center">
          🔔 Appointments
        </router-link>
      </div>
    </div>

    <!-- Today's Schedule Preview -->
    <div class="bg-white rounded-lg shadow p-6">
      <h2 class="text-xl font-bold mb-4">Today's Schedule</h2>
      <div v-if="todaysSchedule.length === 0" class="text-center text-gray-500">
        No appointments scheduled for today
      </div>
      <div v-else class="space-y-3">
        <div v-for="booking in todaysSchedule" :key="booking.session_id" class="border-l-4 border-blue-500 pl-4 py-2">
          <div class="font-semibold">{{ booking.session_time }} - {{ booking.service }}</div>
          <div class="text-gray-600 text-sm">Patient: {{ getPatientName(booking.patient_id) }}</div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../services/api'

const todaysAppointments = ref(0)
const totalPatients = ref(0)
const labReports = ref(0)
const prescriptions = ref(0)
const todaysSchedule = ref([])
const patients = ref([])

const getPatientName = (patientId) => {
  const patient = patients.value.find(p => p.patient_id === patientId)
  return patient ? `${patient.first_name} ${patient.last_name}` : 'Unknown'
}

onMounted(async () => {
  try {
    // Load doctor's schedule
    const scheduleRes = await api.get('/doctor/bookings')
    const allBookings = scheduleRes.data.data.data || []
    todaysSchedule.value = allBookings.slice(0, 5)
    todaysAppointments.value = allBookings.length

    // Load patients
    const patientsRes = await api.get('/patients/')
    patients.value = patientsRes.data.data.data || []
    totalPatients.value = patients.value.length

    // Load lab reports
    const labRes = await api.get('/doctor/lab-reports')
    labReports.value = labRes.data.data.data?.length || 0

    // Load prescriptions
    const rxRes = await api.get('/doctor/prescriptions')
    prescriptions.value = rxRes.data.data.data?.length || 0
  } catch (error) {
    console.error('Error loading doctor dashboard:', error)
  }
})
</script>
