<template>
  <header class="bg-white shadow-md">
    <!-- Barra superior -->
    <div class="bg-[#1a5f7a] text-white py-2">
      <div class="container mx-auto px-4 flex justify-end space-x-4">
      </div>
    </div>

    <!-- Barra de navegación principal -->
    <nav class="container mx-auto px-4 py-4">
      <div class="flex justify-between items-center">
        <!-- Logo -->
        <router-link to="/home" class="flex items-center space-x-2">
          <span class="text-2xl font-bold text-[#1a5f7a]">Avoo</span>
        </router-link>

        <!-- Menú de navegación y botones de acción juntos -->
        <div class="hidden md:flex items-center space-x-8">
          <router-link to="/home" class="nav-link">Home</router-link>
          <router-link to="/guia-alimentos" class="nav-link">Guía de Alimentos</router-link>
          <router-link to="/carga-productos" class="nav-link">Cargar Productos</router-link>
          <router-link to="/users" class="nav-link">Usuarios</router-link>
          <button @click="handleLogout" class="btn-secondary">Cerrar Sesión</button>
        </div>

        <!-- Botón de menú móvil -->
        <button class="md:hidden text-gray-600 hover:text-gray-900">
          <svg class="h-6 w-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16" />
          </svg>
        </button>
      </div>
    </nav>
  </header>
</template>

<script setup lang="ts">
import { useRouter } from 'vue-router'

const router = useRouter()

const handleLogout = () => {
  localStorage.removeItem('isAuthenticated')
  localStorage.removeItem('username')
  router.push('/login')
}
</script> 