import { createRouter, createWebHistory } from 'vue-router'
import Landing from './pages/LandingPage.vue' // Import your landing page
import SignUp from './pages/SignUp.vue'
import SignIn from './pages/SignIn.vue'
import Dashboard from './pages/Dashboard.vue'

const routes = [
  { path: '/', component: Landing }, // Landing page as the default
  { path: '/signup', component: SignUp },
  { path: '/signin', component: SignIn },
  { path: '/dashboard', component: Dashboard }
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
