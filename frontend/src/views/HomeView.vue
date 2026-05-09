<template>
  <div class="dashboard">
    <h1>Energy Dashboard</h1>
    <EnergyChart :data="chartData" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import EnergyChart from '../components/EnergyChart.vue'

const chartData = ref([])

onMounted(async () => {
  try {
    const response = await $axios.get('/readings/latest')
    chartData.value = response.data
  } catch (err) {
    console.error(err)
  }
})
</script>

<style scoped>
.dashboard {
  padding: 20px;
}
</style>
