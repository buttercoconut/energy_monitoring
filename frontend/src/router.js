import { createRouter, createWebHistory } from 'vue-router'
import HomeView from './views/HomeView.vue'
import UserProfile from './components/UserProfile.vue'

const routes = [
  { path: '/', name: 'Home', component: HomeView },
  { path: '/profile', name: 'Profile', component: UserProfile },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
