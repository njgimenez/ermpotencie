<script setup lang="ts">
import { ref, onMounted, watch } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const router = useRouter()
const authStore = useAuthStore()
const isAuthenticated = ref(false)

const navigation = ref([
  { name: 'Inicio', href: '/home' },
  { name: 'Guía de Alimentos', href: '/vademecum' },
  { name: 'Blog', href: '/blog' }
])

onMounted(() => {
  isAuthenticated.value = authStore.isAuthenticated
})

watch(() => authStore.isAuthenticated, (newValue) => {
  isAuthenticated.value = newValue
})

const logout = async () => {
  try {
    await authStore.logout()
    router.push('/login')
  } catch (error) {
    console.error('Error al cerrar sesión:', error)
  }
}
</script>

<template>
  <div class="min-h-screen bg-gray-100">
    <!-- Barra de navegación -->
    <nav class="bg-white shadow-md">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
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
    <main class="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
      <router-view></router-view>
    </main>
  </div>
</template>

<style>
@import '../assets/main.css';
</style> 