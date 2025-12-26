<script setup lang="ts">
import { ref, onMounted, watch } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '../stores/userStore'
import { storeToRefs } from 'pinia'
import ChangePassword from '../components/ChangePassword.vue'

const router = useRouter()
const userStore = useUserStore()

const { isAuthenticated, currentUser } = storeToRefs(userStore)
const showChangePassword = ref(false)
const showAdminMenu = ref(false)

console.log('MainLayout setup: isAuthenticated =', isAuthenticated.value, 'currentUser =', currentUser.value, 'showChangePassword (setup)=', showChangePassword.value) // LOG 1 - Modificado

onMounted(() => {
  console.log('MainLayout mounted: isAuthenticated =', isAuthenticated.value, 'currentUser =', currentUser.value, 'showChangePassword (mounted)=', showChangePassword.value) // LOG 2 - Modificado
  console.log('MainLayout se ha renderizado correctamente') // Mensaje de depuración
  if (currentUser.value && currentUser.value.is_first_login) {
    showChangePassword.value = true
    console.log('MainLayout mounted: currentUser.is_first_login es TRUE, showChangePassword ahora es', showChangePassword.value) // LOG 3 - Nuevo
  }
  
  // Cerrar menú admin al hacer clic fuera
  document.addEventListener('click', (e) => {
    const target = e.target as HTMLElement
    if (!target.closest('.admin-menu-container')) {
      showAdminMenu.value = false
    }
  })
})

watch(currentUser, (newValue) => {
  console.log('MainLayout watch currentUser changed to', newValue, 'showChangePassword (watch inicio)=', showChangePassword.value) // LOG 4 - Modificado
  if (newValue && newValue.is_first_login && !showChangePassword.value) {
    showChangePassword.value = true
    console.log('MainLayout: Abriendo modal de cambio de contraseña por primer login. showChangePassword ahora es', showChangePassword.value) // LOG 5 - Modificado
  }
})

watch(showChangePassword, (newValue) => {
  console.log('MainLayout watch showChangePassword changed to', newValue) // LOG 6 - Nuevo
})

const navigation = ref([
  { name: 'Inicio', href: '/home' },
  { name: 'Guía de Alimentos', href: '/guia-alimentos' },
  { name: 'Blog', href: '/blog' }
])

const adminMenuItems = ref([
  { name: 'Usuarios', href: '/users', icon: '👥' },
  { name: 'Productos', href: '/carga-productos', icon: '📦' }
])

const toggleAdminMenu = () => {
  showAdminMenu.value = !showAdminMenu.value
}

const closeAdminMenu = () => {
  showAdminMenu.value = false
}

const logout = async () => {
  try {
    await userStore.logout()
    router.push('/login')
  } catch (error) {
    console.error('Error al cerrar sesión:', error)
  }
}

const handlePasswordChangeSuccess = () => {
  console.log('MainLayout: Manejador de éxito de cambio de contraseña llamado.')
  showChangePassword.value = false;
}
</script>

<template>
  <div class="min-h-screen bg-gray-100">
    <!-- Barra de navegación -->
    <nav class="bg-white shadow-md">
      <div class="max-w-full px-4 sm:px-6 lg:px-8">
        <div class="flex justify-between h-16">
          <div class="flex-shrink-0 flex items-center">
            <img class="h-8 w-auto" src="/images/logo.png" alt="Avena Logo" />
          </div>
          <div class="flex items-center space-x-4">
            <div class="hidden sm:flex sm:space-x-8">
              <router-link 
                v-for="item in navigation" 
                :key="item.name"
                :to="item.href"
                :class="[
                  $route.path === item.href
                    ? 'border-[#B38B4B] text-[#9E693E]'
                    : 'border-transparent text-gray-500 hover:border-gray-300 hover:text-gray-700',
                  'inline-flex items-center px-1 pt-1 border-b-2 text-sm font-medium'
                ]"
              >
                {{ item.name }}
              </router-link>
            </div>
            
            <!-- Menú de Administrador -->
            <div v-if="isAuthenticated && currentUser && currentUser.role === 'admin'" class="relative admin-menu-container">
              <button
                @click="toggleAdminMenu"
                class="p-2 rounded-lg hover:bg-gray-100 transition-colors duration-200"
                :class="{ 'bg-gray-100': showAdminMenu }"
              >
                <svg class="w-6 h-6 text-gray-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z"></path>
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"></path>
                </svg>
              </button>
              
              <!-- Menú desplegable -->
              <div
                v-if="showAdminMenu"
                class="absolute right-0 mt-2 w-48 bg-white rounded-md shadow-lg py-1 z-50 border border-gray-200"
                @click="closeAdminMenu"
              >
                <router-link
                  v-for="item in adminMenuItems"
                  :key="item.name"
                  :to="item.href"
                  class="flex items-center px-4 py-2 text-sm text-gray-700 hover:bg-gray-100 transition-colors duration-150"
                  :class="{ 'bg-gray-100': $route.path === item.href }"
                >
                  <span class="mr-3">{{ item.icon }}</span>
                  {{ item.name }}
                </router-link>
              </div>
            </div>
            
            <button 
              v-if="isAuthenticated"
              @click="logout" 
              class="btn-secondary"
            >
              Cerrar Sesión
            </button>
          </div>
        </div>
      </div>
    </nav>

    <!-- Contenido principal -->
    <main v-if="!showChangePassword" class="w-full py-6 sm:px-6 lg:px-8">
      <router-view></router-view>
    </main>

    <!-- Modal de Cambio de Contraseña -->
    <ChangePassword
      :show="showChangePassword"
      :is-first-login="currentUser?.is_first_login || false"
      @close="showChangePassword = false"
      @success="handlePasswordChangeSuccess"
    />

    <!-- Footer -->
    <footer class="bg-footer-dark border-t border-gray-700 py-6">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
        <p class="text-gray-300 text-sm">
          &copy; {{ new Date().getFullYear() }} Avena. Todos los derechos reservados.
        </p>
        <div class="mt-2 text-sm text-gray-400">
          <a href="#" class="text-gray-200 hover:text-white px-2">Política de Privacidad</a>
          <span class="text-gray-500">|</span>
          <a href="#" class="text-gray-200 hover:text-white px-2">Términos de Servicio</a>
        </div>
      </div>
    </footer>
  </div>
</template>

<style>
@import '../assets/main.css';
</style> 