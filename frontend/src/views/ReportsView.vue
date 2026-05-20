<template>
  <div class="space-y-6">
    <h1 class="text-3xl font-bold text-gray-800">📈 Reports</h1>
    <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
      <button @click="viewDailyReport" class="btn btn-primary">📊 Daily Report</button>
      <button @click="viewMonthlyReport" class="btn btn-primary">📅 Monthly Report</button>
    </div>
    <div class="bg-white rounded-lg shadow p-6">
      <p class="text-gray-600">Financial reports and analytics...</p>
    </div>
  </div>
</template>

<script setup>
const viewDailyReport = () => alert('Daily report feature coming soon')
const viewMonthlyReport = () => alert('Monthly report feature coming soon')
</script>