<template>
  <div class="flex-1 p-8">
    <div class="max-w-md mx-auto">
      <div class="card">
        <h2 class="text-3xl font-bold mb-6 text-center">Hospital MS Login</h2>
        
        <form @submit.prevent="handleLogin" class="space-y-4">
          <div>
            <label class="block text-sm font-medium mb-2">Email</label>
            <input 
              v-model="email" 
              type="email" 
              class="input"
              placeholder="doctor@hospital.com"
              required
            >
          </div>
          
          <div>
            <label class="block text-sm font-medium mb-2">Password</label>
            <input 
              v-model="password" 
              type="password" 
              class="input"
              placeholder="password123"
              required
            >
          </div>

          <div v-if="error" class="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded">
            {{ error }}
          </div>

          <button 
            type="submit" 
            :disabled="loading"
            class="btn btn-primary w-full"
          >
            {{ loading ? 'Logging in...' : 'Login' }}
          </button>
        </form>

        <div class="mt-6 p-4 bg-blue-50 rounded">
          <p class="text-sm text-gray-600"><strong>Demo Credentials:</strong></p>
          <p class="text-sm">Email: doctor@hospital.com</p>
          <p class="text-sm">Password: password123</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const email = ref('doctor@hospital.com')
const password = ref('password123')
const loading = ref(false)
const error = ref(null)

const handleLogin = async () => {
  loading.value = true
  error.value = null
  
  try {
    await authStore.login(email.value, password.value)
    router.push('/dashboard')
  } catch (err) {
    error.value = err.response?.data?.message || 'Login failed'
  } finally {
    loading.value = false
  }
}
</script>
