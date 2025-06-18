<template>
  <div class="container mx-auto px-4 py-8">
    <div class="flex justify-between items-center mb-6">
      <h1 class="text-2xl font-bold">Gestión de Usuarios</h1>
      <button
        @click="showCreateModal = true"
        class="bg-blue-500 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded"
      >
        Crear Usuario
      </button>
    </div>

    <!-- Tabla de Usuarios -->
    <div class="bg-white shadow-md rounded my-6">
      <table class="min-w-full">
        <thead>
          <tr class="bg-gray-100">
            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">ID</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Usuario</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Rol</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Estado</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Expira</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Acciones</th>
          </tr>
        </thead>
        <tbody class="bg-white divide-y divide-gray-200">
          <tr v-for="user in users" :key="user.id">
            <td class="px-6 py-4 whitespace-nowrap">{{ user.id }}</td>
            <td class="px-6 py-4 whitespace-nowrap">{{ user.username }}</td>
            <td class="px-6 py-4 whitespace-nowrap">{{ user.role }}</td>
            <td class="px-6 py-4 whitespace-nowrap">
              <span
                :class="{
                  'px-2 inline-flex text-xs leading-5 font-semibold rounded-full': true,
                  'bg-green-100 text-green-800': user.is_active,
                  'bg-red-100 text-red-800': !user.is_active
                }"
              >
                {{ user.is_active ? 'Activo' : 'Inactivo' }}
              </span>
            </td>
            <td class="px-6 py-4 whitespace-nowrap">
              {{ user.expires_at ? new Date(user.expires_at).toLocaleDateString() : 'Sin fecha' }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm font-medium">
              <button
                @click="editUser(user)"
                class="text-indigo-600 hover:text-indigo-900 mr-3"
              >
                Editar
              </button>
              <button
                @click="deleteUser(user.id)"
                class="text-red-600 hover:text-red-900"
              >
                Eliminar
              </button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Modal de Creación/Edición -->
    <div v-if="showCreateModal || showEditModal" class="fixed inset-0 bg-gray-600 bg-opacity-50 overflow-y-auto h-full w-full">
      <div class="relative top-20 mx-auto p-5 border w-96 shadow-lg rounded-md bg-white">
        <div class="mt-3">
          <h3 class="text-lg font-medium leading-6 text-gray-900 mb-4">
            {{ showEditModal ? 'Editar Usuario' : 'Crear Usuario' }}
          </h3>
          <form @submit.prevent="showEditModal ? updateUser() : createUser()">
            <div class="mb-4">
              <label class="block text-gray-700 text-sm font-bold mb-2" for="username">
                Usuario
              </label>
              <input
                v-model="userForm.username"
                class="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:shadow-outline"
                id="username"
                type="text"
                required
              >
            </div>
            <!-- Campo de Contraseña solo para Creación -->
            <div class="mb-4" v-if="showCreateModal">
              <label class="block text-gray-700 text-sm font-bold mb-2" for="password">
                Contraseña Inicial
              </label>
              <input
                v-model="userForm.password"
                class="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:shadow-outline"
                id="password"
                type="password"
                required
              >
            </div>
            <div class="mb-4">
              <label class="block text-gray-700 text-sm font-bold mb-2" for="role">
                Rol
              </label>
              <select
                v-model="userForm.role"
                class="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:shadow-outline"
                id="role"
                required
              >
                <option value="admin">Administrador</option>
                <option value="paciente">Paciente</option>
                <option value="staff">Staff</option>
              </select>
            </div>
            <div class="mb-4">
              <label class="block text-gray-700 text-sm font-bold mb-2" for="expires_at">
                Fecha de Expiración
              </label>
              <input
                v-model="userForm.expires_at"
                class="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:shadow-outline"
                id="expires_at"
                type="date"
                required
              >
            </div>
            <div class="mb-4">
              <label class="block text-gray-700 text-sm font-bold mb-2">
                Estado
              </label>
              <div class="flex items-center">
                <input
                  v-model="userForm.is_active"
                  type="checkbox"
                  class="form-checkbox h-5 w-5 text-blue-600"
                >
                <span class="ml-2">Activo</span>
              </div>
            </div>
            <div class="flex justify-end">
              <button
                type="button"
                @click="closeModal"
                class="bg-gray-300 hover:bg-gray-400 text-gray-800 font-bold py-2 px-4 rounded mr-2"
              >
                Cancelar
              </button>
              <button
                type="submit"
                class="bg-blue-500 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded"
              >
                {{ showEditModal ? 'Actualizar' : 'Crear' }}
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useUserStore } from '../stores/userStore'

interface User {
  id: number
  username: string
  role: string
  is_first_login: boolean
  created_at: string
  expires_at: string | null
  is_active: boolean
}

interface UserForm {
  username: string
  password: string
  role: string
  expires_at: string
  is_active: boolean
}

const users = ref<User[]>([])
const userStore = useUserStore()
const showCreateModal = ref(false)
const showEditModal = ref(false)
const userForm = ref<UserForm>({
  username: '',
  password: '',
  role: 'paciente',
  expires_at: '',
  is_active: true
})
const editingUserId = ref<number | null>(null)

onMounted(async () => {
  await loadUsers()
})

async function loadUsers() {
  try {
    await userStore.fetchUsers()
    users.value = userStore.users
  } catch (error) {
    console.error('Error al cargar usuarios:', error)
  }
}

function editUser(user: User) {
  editingUserId.value = user.id
  userForm.value = {
    username: user.username,
    password: '',
    role: user.role,
    expires_at: user.expires_at ? new Date(user.expires_at).toISOString().split('T')[0] : '',
    is_active: user.is_active
  }
  showEditModal.value = true
}

async function createUser() {
  try {
    await userStore.createUser(userForm.value)
    closeModal()
    await loadUsers()
  } catch (error) {
    console.error('Error al crear usuario:', error)
  }
}

async function updateUser() {
  try {
    const { password, ...updateData } = userForm.value
    await userStore.updateUser(editingUserId.value!, updateData)
    await loadUsers()
    closeModal()
  } catch (error) {
    console.error('Error al actualizar usuario:', error)
  }
}

async function deleteUser(id: number) {
  if (confirm('¿Estás seguro de que deseas eliminar este usuario?')) {
    try {
      await userStore.deleteUser(id)
      await loadUsers()
    } catch (error) {
      console.error('Error al eliminar usuario:', error)
    }
  }
}

function closeModal() {
  showCreateModal.value = false
  showEditModal.value = false
  userForm.value = {
    username: '',
    password: '',
    role: 'paciente',
    expires_at: '',
    is_active: true
  }
  editingUserId.value = null
}
</script> 