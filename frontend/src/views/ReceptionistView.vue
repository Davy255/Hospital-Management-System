<template>
  <div class="space-y-6">
    <h1 class="text-3xl font-bold text-gray-800">📞 Receptionist Dashboard</h1>

    <!-- Quick Stats -->
    <div class="grid grid-cols-1 md:grid-cols-4 gap-4">
      <div class="bg-blue-100 rounded-lg p-6">
        <div class="text-gray-600 text-sm">Today's Appointments</div>
        <div class="text-3xl font-bold text-blue-600">{{ todaysBookings }}</div>
      </div>
      <div class="bg-green-100 rounded-lg p-6">
        <div class="text-gray-600 text-sm">Total Patients</div>
        <div class="text-3xl font-bold text-green-600">{{ totalPatients }}</div>
      </div>
      <div class="bg-yellow-100 rounded-lg p-6">
        <div class="text-gray-600 text-sm">Pending Appointments</div>
        <div class="text-3xl font-bold text-yellow-600">{{ pendingAppointments }}</div>
      </div>
      <div class="bg-purple-100 rounded-lg p-6">
        <div class="text-gray-600 text-sm">Available Doctors</div>
        <div class="text-3xl font-bold text-purple-600">{{ availableDoctors }}</div>
      </div>
    </div>

    <!-- Quick Actions -->
    <div class="bg-white rounded-lg shadow p-6">
      <h2 class="text-xl font-bold mb-4">Quick Actions</h2>
      <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
        <router-link to="/appointments" class="btn btn-primary text-center">
          📅 Book Appointment
        </router-link>
        <router-link to="/patients" class="btn btn-primary text-center">
          👥 Register Patient
        </router-link>
        <button @click="checkInPatient" class="btn btn-success text-center">
          ✓ Check In Patient
        </button>
      </div>
    </div>

    <!-- Pending Appointments -->
    <div class="bg-white rounded-lg shadow p-6">
      <h2 class="text-xl font-bold mb-4">Pending Appointments</h2>
      <div v-if="pendingBookings.length === 0" class="text-center text-gray-500 py-8">
        No pending appointments
      </div>
      <div v-else class="space-y-3">
        <div v-for="booking in pendingBookings" :key="booking.session_id" class="border-l-4 border-yellow-500 pl-4 py-3 hover:bg-gray-50 cursor-pointer" @click="selectBooking(booking)">
          <div class="font-semibold">{{ booking.session_date }} at {{ booking.session_time }}</div>
          <div class="text-gray-600 text-sm">
            Patient: {{ getPatientName(booking.patient_id) }} | Service: {{ booking.service }}
          </div>
          <button @click.stop="checkInBooking(booking.session_id)" class="text-green-600 hover:underline text-sm mt-2">
            ✓ Check In
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../services/api'

const todaysBookings = ref(0)
const totalPatients = ref(0)
const pendingAppointments = ref(0)
const availableDoctors = ref(0)
const pendingBookings = ref([])
const patients = ref([])

const getPatientName = (patientId) => {
  const patient = patients.value.find(p => p.patient_id === patientId)
  return patient ? `${patient.first_name} ${patient.last_name}` : 'Unknown'
}

const checkInPatient = () => {
  alert('Select an appointment to check in a patient')
}

const selectBooking = (booking) => {
  // Can implement modal or navigate
}

const checkInBooking = async (bookingId) => {
  try {
    await api.put(`/receptionist/bookings/${bookingId}/check-in`)
    // Reload data
    onMounted()
    alert('Patient checked in successfully')
  } catch (error) {
    alert('Error checking in: ' + error.response?.data?.message)
  }
}

onMounted(async () => {
  try {
    // Load dashboard data
    const dashRes = await api.get('/receptionist/dashboard')
    const dash = dashRes.data.data
    todaysBookings.value = dash.todays_bookings || 0
    totalPatients.value = dash.total_patients || 0
    pendingAppointments.value = dash.pending_appointments || 0
    availableDoctors.value = dash.doctors_available || 0

    // Load pending bookings
    const bookingsRes = await api.get('/bookings/?status=PENDING')
    pendingBookings.value = (bookingsRes.data.data.data || []).slice(0, 5)

    // Load patients
    const patientsRes = await api.get('/patients/')
    patients.value = patientsRes.data.data.data || []
  } catch (error) {
    console.error('Error loading receptionist dashboard:', error)
  }
})
</script>
