<template>
  <div class="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 p-4 flex items-center justify-center">
    <div class="bg-white rounded-lg shadow-xl p-8 max-w-md w-full text-center">
      <div class="text-6xl mb-4">404</div>
      <h1 class="text-3xl font-bold text-gray-800 mb-4">Page Not Found</h1>
      <p class="text-gray-600 mb-8">Sorry, the page you're looking for doesn't exist.</p>
      <router-link to="/dashboard" class="btn btn-primary">
        ← Back to Dashboard
      </router-link>
    </div>
  </div>
</template>

<script setup>
</script>
