<template>
  <div class="p-8">
    <h1 class="text-3xl font-bold mb-8">🛡️ Insurance Claims (SHA)</h1>
    
    <div v-if="loading" class="text-center py-8">
      <p class="text-gray-600">Loading claims...</p>
    </div>

    <div v-else class="grid gap-4">
      <div v-for="claim in claims" :key="claim.claim_id" class="card">
        <div class="grid grid-cols-3 gap-4">
          <div>
            <p class="text-gray-600 text-sm">Claim Reference</p>
            <p class="font-bold">{{ claim.claim_reference }}</p>
          </div>
          <div>
            <p class="text-gray-600 text-sm">Amount Claimed</p>
            <p class="font-bold">KES {{ claim.amount_claimed }}</p>
          </div>
          <div>
            <p class="text-gray-600 text-sm">Status</p>
            <p :class="getStatusClass(claim.claim_status)">
              {{ claim.claim_status }}
            </p>
          </div>
          <div>
            <p class="text-gray-600 text-sm">Coverage Type</p>
            <p class="font-bold">{{ claim.coverage_type }}</p>
          </div>
          <div>
            <p class="text-gray-600 text-sm">Amount Approved</p>
            <p class="font-bold">KES {{ claim.amount_approved || 'N/A' }}</p>
          </div>
          <div>
            <p class="text-gray-600 text-sm">Claim Date</p>
            <p class="font-bold">{{ claim.claim_date }}</p>
          </div>
        </div>
      </div>

      <div v-if="claims.length === 0" class="text-center py-8">
        <p class="text-gray-600">No insurance claims found</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { shaService } from '../services/api'

const claims = ref([])
const loading = ref(false)

const loadClaims = async () => {
  loading.value = true
  try {
    const res = await shaService.list()
    claims.value = res.data.data.data || []
  } catch (err) {
    console.error('Failed to load claims:', err)
  } finally {
    loading.value = false
  }
}

const getStatusClass = (status) => {
  const classes = {
    'APPROVED': 'bg-green-100 text-green-800 px-2 py-1 rounded font-bold',
    'SUBMITTED': 'bg-blue-100 text-blue-800 px-2 py-1 rounded font-bold',
    'UNDER_REVIEW': 'bg-yellow-100 text-yellow-800 px-2 py-1 rounded font-bold',
    'REJECTED': 'bg-red-100 text-red-800 px-2 py-1 rounded font-bold',
    'PAID': 'bg-green-100 text-green-800 px-2 py-1 rounded font-bold'
  }
  return classes[status] || 'px-2 py-1 rounded font-bold'
}

onMounted(loadClaims)
</script>
