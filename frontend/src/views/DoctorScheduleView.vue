<template>
  <div class="space-y-6">
    <h1 class="text-3xl font-bold text-gray-800">📅 Doctor's Schedule</h1>
    
    <div class="bg-white rounded-lg shadow p-6">
      <p class="text-gray-600 mb-4">Upcoming appointments...</p>
      <div v-if="bookings.length === 0" class="text-center py-8 text-gray-500">
        No upcoming appointments
      </div>
      <div v-else class="space-y-3">
        <div v-for="booking in bookings" :key="booking.session_id" class="border-l-4 border-blue-500 pl-4 py-3 hover:bg-gray-50">
          <div class="font-semibold">{{ booking.session_date }} at {{ booking.session_time }}</div>
          <div class="text-gray-600">{{ booking.service }}</div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../services/api'

const bookings = ref([])

onMounted(async () => {
  try {
    const res = await api.get('/doctor/bookings')
    bookings.value = res.data.data.data || []
  } catch (error) {
    console.error('Error:', error)
  }
})
</script>
