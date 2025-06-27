<template>
  <div class="relative min-h-screen flex items-center justify-center">
    <!-- Main background image with overlay and blur -->
    <div
      class="absolute inset-0 w-full h-full bg-cover bg-center z-0 filter blur-md"
      style="background-image: url('/images/bgtest.png');"
    >
      <div class="absolute inset-0 bg-white opacity-60"></div>
    </div>

    <!-- Login Card Container -->
    <div class="relative bg-white rounded-lg shadow-xl max-w-sm w-full z-10 overflow-hidden">
      <!-- Top Section of the Card with Diagonal Cut and Background Image (bgtest.png) -->
      <div
        class="relative h-48 bg-cover bg-center"
        style="background-image: url('/images/bgtest.png'); clip-path: polygon(0 0, 100% 0, 100% 75%, 0% 100%);"
      >
        <!-- This div will act as the image header for the form, diagonally cut -->
      </div>

      <!-- Rectangular Logo container positioned over the diagonal cut -->
      <div class="absolute top-32 left-1/2 -translate-x-1/2 w-40 h-24 rounded-xl overflow-hidden border-4 border-logo-border shadow-lg bg-white flex items-center justify-center z-20">
        <img
          src="/images/logo.png"
          alt="Logo Avena"
          class="w-auto h-full object-contain"
        />
      </div>

      <!-- Form Content Area -->
      <div class="px-8 pb-8 pt-20">
        <form class="space-y-6" @submit.prevent="handleLogin">
          <div>
            <label for="username" class="sr-only">Usuario</label>
            <input
              id="username"
              v-model="username"
              name="username"
              type="text"
              required
              class="appearance-none block w-full px-3 py-2 border border-gray-300 placeholder-gray-500 text-gray-900 focus:outline-none focus:ring-primary focus:border-primary focus:z-10 sm:text-sm rounded-md"
              placeholder="Usuario"
            />
          </div>
          <div>
            <label for="password" class="sr-only">Contraseña</label>
            <input
              id="password"
              v-model="password"
              name="password"
              type="password"
              required
              class="appearance-none block w-full px-3 py-2 border border-gray-300 placeholder-gray-500 text-gray-900 focus:outline-none focus:ring-primary focus:border-primary focus:z-10 sm:text-sm rounded-md"
              placeholder="Contraseña"
            />
          </div>

          <div>
            <button
              type="submit"
              :disabled="loading"
              class="group relative w-full flex justify-center py-2 px-4 border border-transparent text-sm font-medium rounded-md text-white bg-primary hover:bg-primary-dark focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary"
            >
              <span v-if="loading">Cargando...</span>
              <span v-else>Iniciar Sesión</span>
            </button>
          </div>

          <div v-if="error" class="text-red-500 text-center text-sm">
            {{ error }}
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '../stores/userStore'

const router = useRouter()
const userStore = useUserStore()

const username = ref('')
const password = ref('')
const loading = ref(false)
const error = ref('')

const handleLogin = async () => {
  try {
    loading.value = true
    error.value = ''
    await userStore.login(username.value, password.value)
    console.log('Estado de isAuthenticated después del login:', userStore.isAuthenticated);
    console.log('Redirigiendo a /home después del login exitoso');
    router.push('/home')
  } catch (err: any) {
    if (err.response && err.response.status === 401) {
      error.value = 'Usuario o contraseña incorrectos.'
    } else {
      error.value = err.message || 'Error al iniciar sesión. Inténtelo de nuevo.'
    }
  } finally {
    loading.value = false
  }
}
</script> 