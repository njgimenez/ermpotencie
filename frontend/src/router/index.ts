import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import MainLayout from '../layouts/MainLayout.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      redirect: '/login'
    },
    {
      path: '/login',
      name: 'login',
      component: () => import('../views/Login.vue')
    },
    {
      path: '/', // Parent route for authenticated views
      component: MainLayout,
      children: [
        {
          path: 'home',
          name: 'home',
          component: () => import('../views/Home.vue'),
          meta: { requiresAuth: true }
        },
        {
          path: 'vademecum',
          name: 'vademecum',
          component: () => import('../views/Vademecum.vue'),
          meta: { requiresAuth: true }
        },
        {
          path: 'carga-productos',
          name: 'carga-productos',
          component: () => import('../views/CargaProductos.vue'),
          meta: { requiresAuth: true }
        },
        {
          path: 'blog',
          name: 'blog',
          component: () => import('../views/Blog.vue'),
          meta: { requiresAuth: true }
        }
      ]
    }
  ]
})

// Guardia de navegación
router.beforeEach((to, from, next) => {
  const authStore = useAuthStore()
  
  if (to.meta.requiresAuth && !authStore.isAuthenticated) {
    next('/login')
  } else if (to.path === '/login' && authStore.isAuthenticated) {
    next('/home')
  } else {
    next()
  }
})

export default router 