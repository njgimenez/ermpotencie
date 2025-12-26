import { createRouter, createWebHistory } from 'vue-router'
import { useUserStore } from '../stores/userStore'
import MainLayout from '../layouts/MainLayout.vue'

console.log('Archivo router/index.ts cargado y procesado.'); // Log de prueba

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
          path: 'guia-alimentos',
          name: 'guia-alimentos',
          component: () => import('../views/GuiaAlimentos.vue'),
          meta: { requiresAuth: true }
        },
        {
          path: 'carga-productos',
          name: 'carga-productos',
          component: () => import('../views/CargaProductos.vue'),
          meta: { requiresAuth: true }
        },
        {
          path: 'alimentos/editar/:id',
          name: 'edit-alimento',
          component: () => import('../views/EditAlimento.vue'),
          meta: { requiresAuth: true, requiresAdmin: true }
        },
        {
          path: 'blog',
          name: 'blog',
          component: () => import('../views/Blog.vue'),
          meta: { requiresAuth: true }
        },
        {
          path: 'blog/:id',
          name: 'blog-post',
          component: () => import('../views/BlogPost.vue'),
          meta: { requiresAuth: true }
        },
        {
          path: 'blog/add',
          name: 'add-blog-post',
          component: () => import('../views/AddBlogPost.vue'),
          meta: { requiresAuth: true, requiresAdmin: true }
        },
        {
          path: 'blog/edit/:id',
          name: 'edit-blog-post',
          component: () => import('../views/EditBlogPost.vue'),
          meta: { requiresAuth: true, requiresAdmin: true }
        },
        {
          path: 'users',
          name: 'users',
          component: () => import('../views/Users.vue'),
          meta: { requiresAuth: true, requiresAdmin: true }
        }
      ]
    }
  ]
})

// Variable para controlar si el fetch inicial ya se hizo
let initialAuthCheckDone = false;

// Guardia de navegación
router.beforeEach(async (to, from, next) => {
  const userStore = useUserStore();

  console.log(`[Router Guard] Navegando a: ${to.path}`);
  console.log(`[Router Guard] userStore.isAuthenticated: ${userStore.isAuthenticated}`);
  console.log(`[Router Guard] userStore.token: ${userStore.token ? 'presente' : 'ausente'}`);
  console.log(`[Router Guard] initialAuthCheckDone: ${initialAuthCheckDone}`);

  // Realizar la verificación de autenticación inicial solo una vez
  if (!initialAuthCheckDone && userStore.token) {
    console.log('[Router Guard] Intentando fetchCurrentUser porque hay token pero no isAuthenticated');
    try {
      await userStore.fetchCurrentUser();
      console.log('[Router Guard] Fetch inicial completado. currentUser:', userStore.currentUser);
    } catch (error) {
      console.error("[Router Guard] Error en la verificación de autenticación inicial:", error);
      userStore.logout(); // Limpiar si el token no es válido
    }
    finally {
      initialAuthCheckDone = true;
    }
  } else if (!userStore.token) { 
    initialAuthCheckDone = true;
  }

  console.log(`[Router Guard] Después de fetch/check: isAuthenticated: ${userStore.isAuthenticated}, currentUser:`, userStore.currentUser);

  // Si intenta acceder a /login y ya está autenticado, redirigir a home
  if (to.path === '/login' && userStore.isAuthenticated) {
    console.log('[Router Guard] Redirigiendo de /login a /home (ya autenticado)');
    return next('/home');
  }

  // Si la ruta requiere autenticación y el usuario NO está autenticado
  if (to.meta.requiresAuth && !userStore.isAuthenticated) {
    console.log('[Router Guard] Ruta requiere autenticación, pero usuario NO está autenticado. Redirigiendo a /login');
    return next('/login');
  }

  // Si la ruta requiere admin y el usuario NO está autenticado o no es admin
  if (to.meta.requiresAdmin) {
    console.log(`[Router Guard] Ruta requiere admin. Rol actual de currentUser: ${userStore.currentUser?.role}`);
    if (!userStore.isAuthenticated || userStore.currentUser?.role !== 'admin') {
      console.log('[Router Guard] Ruta requiere admin, pero usuario no cumple. Redirigiendo a /home');
      return next('/home'); // Redirige a home si no es admin
    }
  }

  // En cualquier otro caso, proceder
  console.log('[Router Guard] Permitiendo navegación.');
  next();
});

export default router 