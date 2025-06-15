import { createRouter, createWebHistory } from 'vue-router'
import { useUserStore } from '../stores/userStore'
import MainLayout from '../layouts/MainLayout.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/login',
      name: 'login',
      component: () => import('../views/Login.vue'),
      meta: { requiresAuth: false }
    },
    {
      path: '/',
      component: MainLayout,
      meta: { requiresAuth: true },
      children: [
        {
          path: '',
          name: 'home',
          component: () => import('../views/Home.vue')
        },
        {
          path: 'users',
          name: 'users',
          component: () => import('../views/Users.vue'),
          meta: { requiresAdmin: true }
        },
        {
          path: 'vademecum',
          name: 'vademecum',
          component: () => import('../views/Vademecum.vue'),
        },
        {
          path: 'blog',
          name: 'blog',
          component: () => import('../views/Blog.vue'),
        },
        {
          path: 'carga-productos',
          name: 'carga-productos',
          component: () => import('../views/CargaProductos.vue'),
        }
      ]
    },
    {
      path: '/:pathMatch(.*)*',
      name: 'NotFound',
      redirect: '/'
    }
  ]
})

// Variable para controlar si el fetch inicial ya se hizo
let initialAuthCheckDone = false;

router.beforeEach(async (to, from, next) => {
  const userStore = useUserStore()

  // Realizar la verificación de autenticación inicial solo una vez
  if (!initialAuthCheckDone && userStore.token) {
    try {
      await userStore.fetchCurrentUser();
    } catch (error) {
      console.error("Error en la verificación de autenticación inicial:", error);
      userStore.logout(); // Limpiar si el token no es válido
    }
    finally {
      initialAuthCheckDone = true;
    }
  } else if (!userStore.token) { // Si no hay token, no es necesario hacer un fetch, la verificación inicial ya está hecha
    initialAuthCheckDone = true;
  }

  // Si intenta acceder a /login y ya está autenticado, redirigir a home
  if (to.path === '/login' && userStore.isAuthenticated) {
    return next('/');
  }

  // Si la ruta requiere autenticación y el usuario NO está autenticado
  if (to.meta.requiresAuth && !userStore.isAuthenticated) {
    return next('/login');
  }

  // Si la ruta requiere admin y el usuario NO está autenticado o no es admin
  if (to.meta.requiresAdmin && (!userStore.isAuthenticated || userStore.currentUser?.role !== 'admin')) {
    return next('/');
  }

  // En cualquier otro caso, proceder
  next();
});

export default router 