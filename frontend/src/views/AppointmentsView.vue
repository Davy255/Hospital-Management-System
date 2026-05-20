<template>
  <div class="space-y-6">
    <div class="flex justify-between items-center">
      <h1 class="text-3xl font-bold text-gray-800">📅 Appointments</h1>
      <button v-if="hasRole(['receptionist'])" @click="showBookingModal = true" class="btn btn-primary">
        ➕ Book Appointment
      </button>
    </div>

    <!-- Status Filter -->
    <div class="flex gap-2 flex-wrap">
      <button
        v-for="status in ['ALL', 'PENDING', 'CONFIRMED', 'COMPLETED', 'CANCELLED']"
        :key="status"
        @click="selectedStatus = status"
        :class="[
          'px-4 py-2 rounded-lg font-medium transition',
          selectedStatus === status
            ? 'bg-indigo-600 text-white'
            : 'bg-gray-200 text-gray-800 hover:bg-gray-300'
        ]"
      >
        {{ status }}
      </button>
    </div>

    <!-- Appointments Table -->
    <div class="bg-white rounded-lg shadow overflow-hidden">
      <table class="w-full">
        <thead class="bg-gray-100 border-b">
          <tr>
            <th class="px-6 py-3 text-left text-sm font-semibold text-gray-700">Date & Time</th>
            <th class="px-6 py-3 text-left text-sm font-semibold text-gray-700">Patient</th>
            <th class="px-6 py-3 text-left text-sm font-semibold text-gray-700">Doctor</th>
            <th class="px-6 py-3 text-left text-sm font-semibold text-gray-700">Service</th>
            <th class="px-6 py-3 text-left text-sm font-semibold text-gray-700">Status</th>
            <th class="px-6 py-3 text-left text-sm font-semibold text-gray-700">Actions</th>
          </tr>
        </thead>
        <tbody class="divide-y">
          <tr v-for="booking in filteredBookings" :key="booking.session_id" class="hover:bg-gray-50">
            <td class="px-6 py-4 text-sm">
              <div>{{ formatDate(booking.session_date) }}</div>
              <div class="text-gray-600">{{ booking.session_time }}</div>
            </td>
            <td class="px-6 py-4 text-sm">
              {{ getPatientName(booking.patient_id) }}
            </td>
            <td class="px-6 py-4 text-sm">
              {{ booking.staff_name || 'Unassigned' }}
            </td>
            <td class="px-6 py-4 text-sm">{{ booking.service }}</td>
            <td class="px-6 py-4 text-sm">
              <span :class="[
                'px-3 py-1 rounded-full text-xs font-semibold',
                booking.status === 'CONFIRMED' ? 'bg-green-100 text-green-800' :
                booking.status === 'PENDING' ? 'bg-yellow-100 text-yellow-800' :
                booking.status === 'COMPLETED' ? 'bg-blue-100 text-blue-800' :
                'bg-red-100 text-red-800'
              ]">
                {{ booking.status }}
              </span>
            </td>
            <td class="px-6 py-4 text-sm space-x-2">
              <button
                v-if="hasRole(['receptionist']) && booking.status === 'PENDING'"
                @click="checkInBooking(booking.session_id)"
                class="text-green-600 hover:underline"
              >
                ✓ Check In
              </button>
              <button
                v-if="hasRole(['doctor']) && booking.status === 'CONFIRMED'"
                @click="completeBooking(booking.session_id)"
                class="text-blue-600 hover:underline"
              >
                Complete
              </button>
            </td>
          </tr>
        </tbody>
      </table>
      <div v-if="bookings.length === 0" class="text-center py-8 text-gray-500">
        No appointments found
      </div>
    </div>

    <!-- Booking Modal -->
    <div v-if="showBookingModal" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
      <div class="bg-white rounded-lg p-8 max-w-md w-full">
        <h2 class="text-2xl font-bold mb-6">Book Appointment</h2>
        
        <form @submit.prevent="saveBooking" class="space-y-4">
          <div>
            <label class="block text-sm font-medium mb-2">Patient</label>
            <select v-model="newBooking.patient_id" required class="input">
              <option value="">Select patient</option>
              <option v-for="patient in patients" :key="patient.patient_id" :value="patient.patient_id">
                {{ patient.first_name }} {{ patient.last_name }}
              </option>
            </select>
          </div>

          <div>
            <label class="block text-sm font-medium mb-2">Date</label>
            <input v-model="newBooking.session_date" type="date" required class="input">
          </div>

          <div>
            <label class="block text-sm font-medium mb-2">Time</label>
            <input v-model="newBooking.session_time" type="time" required class="input">
          </div>

          <div>
            <label class="block text-sm font-medium mb-2">Service</label>
            <input v-model="newBooking.service" type="text" placeholder="e.g., Consultation" required class="input">
          </div>

          <div>
            <label class="block text-sm font-medium mb-2">Doctor (Optional)</label>
            <select v-model="newBooking.staff_id" class="input">
              <option value="">Unassigned</option>
              <option value="1">Dr. John Doctor</option>
            </select>
          </div>

          <div>
            <label class="block text-sm font-medium mb-2">Notes</label>
            <textarea v-model="newBooking.notes" class="input" rows="3"></textarea>
          </div>

          <div class="flex gap-4">
            <button type="button" @click="showBookingModal = false" class="btn btn-secondary flex-1">
              Cancel
            </button>
            <button type="submit" class="btn btn-primary flex-1">
              Book
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useAuthStore } from '../stores/auth'
import api from '../services/api'

const authStore = useAuthStore()
const bookings = ref([])
const patients = ref([])
const selectedStatus = ref('ALL')
const showBookingModal = ref(false)

const newBooking = ref({
  patient_id: '',
  session_date: '',
  session_time: '',
  service: '',
  staff_id: '',
  notes: ''
})

const filteredBookings = computed(() => {
  if (selectedStatus.value === 'ALL') {
    return bookings.value
  }
  return bookings.value.filter(b => b.status === selectedStatus.value)
})

const hasRole = (roles) => authStore.hasRole(roles)

const formatDate = (date) => {
  return new Date(date).toLocaleDateString()
}

const getPatientName = (patientId) => {
  const patient = patients.value.find(p => p.patient_id === patientId)
  return patient ? `${patient.first_name} ${patient.last_name}` : 'Unknown'
}

onMounted(async () => {
  try {
    const bookingsRes = await api.get('/bookings/')
    bookings.value = bookingsRes.data.data.data || []

    const patientsRes = await api.get('/patients/')
    patients.value = patientsRes.data.data.data || []
  } catch (error) {
    console.error('Error loading data:', error)
  }
})

const saveBooking = async () => {
  try {
    await api.post('/bookings/', newBooking.value)
    showBookingModal.value = false
    // Reload bookings
    const res = await api.get('/bookings/')
    bookings.value = res.data.data.data || []
    newBooking.value = { patient_id: '', session_date: '', session_time: '', service: '', staff_id: '', notes: '' }
  } catch (error) {
    alert('Error booking appointment: ' + error.response?.data?.message)
  }
}

const checkInBooking = async (bookingId) => {
  try {
    await api.put(`/receptionist/bookings/${bookingId}/check-in`)
    const res = await api.get('/bookings/')
    bookings.value = res.data.data.data || []
  } catch (error) {
    alert('Error checking in: ' + error.response?.data?.message)
  }
}

const completeBooking = async (bookingId) => {
  try {
    await api.put(`/doctor/bookings/${bookingId}/complete`)
    const res = await api.get('/bookings/')
    bookings.value = res.data.data.data || []
  } catch (error) {
    alert('Error completing booking: ' + error.response?.data?.message)
  }
}
</script>
