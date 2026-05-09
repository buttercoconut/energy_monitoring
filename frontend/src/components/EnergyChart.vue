<template>
  <div class="chart-container">
    <canvas id="energyChart"></canvas>
  </div>
</template>

<script setup>
import { onMounted, watch } from 'vue'
import Chart from 'chart.js/auto'

const props = defineProps({
  data: {
    type: Array,
    required: true,
  },
})

let chartInstance = null

const renderChart = () => {
  const ctx = document.getElementById('energyChart').getContext('2d')
  const labels = props.data.map((d) => d.timestamp)
  const values = props.data.map((d) => d.value)

  if (chartInstance) chartInstance.destroy()

  chartInstance = new Chart(ctx, {
    type: 'line',
    data: {
      labels,
      datasets: [
        {
          label: 'Energy Consumption (kWh)',
          data: values,
          borderColor: '#42b983',
          backgroundColor: 'rgba(66,185,131,0.2)',
          fill: true,
        },
      ],
    },
    options: {
      responsive: true,
      scales: {
        x: { display: true, title: { display: true, text: 'Timestamp' } },
        y: { display: true, title: { display: true, text: 'kWh' } },
      },
    },
  })
}

onMounted(() => {
  renderChart()
})

watch(
  () => props.data,
  () => {
    renderChart()
  },
  { deep: true }
)
</script>

<style scoped>
.chart-container {
  width: 100%;
  height: 400px;
}
</style>
