<template>
  <div class="profile">
    <h2>User Profile</h2>
    <div v-if="user">
      <p>Username: {{ user.username }}</p>
      <p>Email: {{ user.email }}</p>
    </div>
    <div v-else></ div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'

const user = ref(null)

onMounted(async () => {
  try {
    const response = await $axios.get('/users/me')
    user.value = response.data
  } catch (err) {
    console.error(err)
  }
})
</script>

<style scoped>
.profile {
  padding: 20px;
}
</style>
