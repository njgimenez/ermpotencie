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

console.log('MainLayout setup: isAuthenticated =', isAuthenticated.value, 'currentUser =', currentUser.value, 'showChangePassword (setup)=', showChangePassword.value) // LOG 1 - Modificado

onMounted(() => {
  console.log('MainLayout mounted: isAuthenticated =', isAuthenticated.value, 'currentUser =', currentUser.value, 'showChangePassword (mounted)=', showChangePassword.value) // LOG 2 - Modificado
  if (currentUser.value && currentUser.value.is_first_login) {
    showChangePassword.value = true
    console.log('MainLayout mounted: currentUser.is_first_login es TRUE, showChangePassword ahora es', showChangePassword.value) // LOG 3 - Nuevo
  }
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
  { name: 'Inicio', href: '/' },
  { name: 'Guía de Alimentos', href: '/vademecum' },
  { name: 'Blog', href: '/blog' }
])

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
              <router-link
                v-if="currentUser && currentUser.role === 'admin'"
                to="/users"
                :class="[
                  $route.path === '/users'
                    ? 'border-[#B38B4B] text-[#9E693E]'
                    : 'border-transparent text-gray-500 hover:border-gray-300 hover:text-gray-700',
                  'inline-flex items-center px-1 pt-1 border-b-2 text-sm font-medium'
                ]"
              >
                Usuarios
              </router-link>
            </div>
            <router-link 
              v-if="isAuthenticated"
              to="/carga-productos"
              class="btn-primary"
            >
              Cargar Productos
            </router-link>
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