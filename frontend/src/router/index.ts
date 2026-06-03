import { createRouter, createWebHistory } from 'vue-router'
import Items from '../components/Listings/Items.vue'
import Profile from '../components/Profile/Profile.vue'
import Login from '../components/Login/Login.vue'
import Register from '../components/Register/Register.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      name: 'home',
      component: Items
    },
    {
      path: '/profile',
      name: 'profile',
      component: Profile
    },
    {
      path: '/login',
      name: 'login',
      component: Login
    },
    {
      path: '/register',
      name: 'register',
      component: Register
    }
  ]
})

export default router