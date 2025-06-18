<template>
  <div class="fixed inset-0 bg-gray-600 bg-opacity-50 overflow-y-auto h-full w-full" v-if="show">
    <div class="relative top-20 mx-auto p-5 border w-96 shadow-lg rounded-md bg-white">
      <div class="mt-3">
        <h3 class="text-lg font-medium leading-6 text-gray-900 mb-4">
          Cambiar Contraseña
        </h3>
        <form @submit.prevent="handleSubmit">
          <div class="mb-4" v-if="!isFirstLogin">
            <label class="block text-gray-700 text-sm font-bold mb-2" for="currentPassword">
              Contraseña Actual
            </label>
            <input
              v-model="form.current_password"
              class="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:shadow-outline"
              id="currentPassword"
              type="password"
              required
            >
          </div>
          <div class="mb-4">
            <label class="block text-gray-700 text-sm font-bold mb-2" for="newPassword">
              Nueva Contraseña
            </label>
            <input
              v-model="form.new_password"
              class="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:shadow-outline"
              id="newPassword"
              type="password"
              required
            >
          </div>
          <div class="mb-4">
            <label class="block text-gray-700 text-sm font-bold mb-2" for="confirmPassword">
              Confirmar Nueva Contraseña
            </label>
            <input
              v-model="confirmPassword"
              class="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:shadow-outline"
              id="confirmPassword"
              type="password"
              required
            >
          </div>
          <div class="flex justify-end">
            <button
              type="button"
              @click="$emit('close')"
              class="bg-gray-300 hover:bg-gray-400 text-gray-800 font-bold py-2 px-4 rounded mr-2"
            >
              Cancelar
            </button>
            <button
              type="submit"
              class="bg-blue-500 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded"
            >
              Cambiar Contraseña
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useUserStore } from '../stores/userStore'

defineProps<{
  show: boolean
  isFirstLogin: boolean
}>()

const emit = defineEmits(['close', 'password-changed'])

const userStore = useUserStore()
const form = ref({
  current_password: '',
  new_password: ''
})
const confirmPassword = ref('')

async function handleSubmit() {
  if (form.value.new_password !== confirmPassword.value) {
    alert('Las contraseñas no coinciden')
    return
  }

  try {
    await userStore.changePassword(form.value)
    emit('password-changed')
    emit('close')
  } catch (error) {
    console.error('Error al cambiar contraseña:', error)
    alert('Error al cambiar la contraseña')
  }
}
</script> 