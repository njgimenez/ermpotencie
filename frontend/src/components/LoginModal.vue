<template>
  <div v-if="isOpen" class="fixed inset-0 z-50 overflow-y-auto">
    <!-- Overlay con fondo semi-transparente -->
    <div class="fixed inset-0 bg-black bg-opacity-50 transition-opacity"></div>

    <!-- Contenedor del modal -->
    <div class="flex min-h-full items-center justify-center p-4">
      <div class="relative w-full max-w-md transform overflow-hidden rounded-lg bg-white shadow-xl transition-all">
        <!-- Header del modal -->
        <div class="bg-[#1a5f7a] px-6 py-4">
          <div class="flex items-center justify-between">
            <h3 class="text-xl font-semibold text-white">Avoo - Iniciar Sesión</h3>
            <button @click="$emit('close')" class="text-white hover:text-gray-200">
              <svg class="h-6 w-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
              </svg>
            </button>
          </div>
        </div>

        <!-- Contenido del modal -->
        <div class="px-6 py-4">
          <form @submit.prevent="handleSubmit" class="space-y-4">
            <div>
              <label for="email" class="block text-sm font-medium text-gray-700">Correo electrónico</label>
              <input
                type="email"
                id="email"
                v-model="email"
                class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-[#1a5f7a] focus:ring-[#1a5f7a]"
                required
              />
            </div>

            <div>
              <label for="password" class="block text-sm font-medium text-gray-700">Contraseña</label>
              <input
                type="password"
                id="password"
                v-model="password"
                class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-[#1a5f7a] focus:ring-[#1a5f7a]"
                required
              />
            </div>

            <div class="flex items-center justify-between">
              <div class="flex items-center">
                <input
                  id="remember"
                  type="checkbox"
                  v-model="rememberMe"
                  class="h-4 w-4 rounded border-gray-300 text-[#1a5f7a] focus:ring-[#1a5f7a]"
                />
                <label for="remember" class="ml-2 block text-sm text-gray-700">Recordarme</label>
              </div>
              <a href="#" class="text-sm text-[#1a5f7a] hover:text-[#2c88b0]">¿Olvidaste tu contraseña?</a>
            </div>

            <div>
              <button
                type="submit"
                class="w-full rounded-md bg-[#1a5f7a] px-4 py-2 text-white hover:bg-[#2c88b0] focus:outline-none focus:ring-2 focus:ring-[#1a5f7a] focus:ring-offset-2"
              >
                Iniciar Sesión
              </button>
            </div>
          </form>

          <div class="mt-4 text-center">
            <p class="text-sm text-gray-600">
              ¿No tienes una cuenta?
              <a href="#" class="text-[#1a5f7a] hover:text-[#2c88b0]">Regístrate aquí</a>
            </p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'

const props = defineProps<{
  isOpen: boolean
}>()

const emit = defineEmits<{
  (e: 'close'): void
  (e: 'login', credentials: { email: string; password: string; rememberMe: boolean }): void
}>()

const email = ref('')
const password = ref('')
const rememberMe = ref(false)

const handleSubmit = () => {
  emit('login', {
    email: email.value,
    password: password.value,
    rememberMe: rememberMe.value
  })
}
</script> 