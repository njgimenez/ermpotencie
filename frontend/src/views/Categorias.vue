<template>
  <div class="container mx-auto px-4 py-8">
    <h1 class="text-3xl font-bold mb-6">Categorías</h1>
    <div class="bg-white rounded-lg shadow-md p-6">
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        <div v-for="categoria in categorias" :key="categoria.id" class="border rounded-lg p-4">
          <h3 class="text-xl font-semibold">{{ categoria.nombre }}</h3>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { apiEndpoints } from '../config/api'

interface Categoria {
  id: number
  nombre: string
}

const categorias = ref<Categoria[]>([])

const fetchCategorias = async () => {
  try {
    const response = await fetch(apiEndpoints.categorias.list())
    const data = await response.json()
    categorias.value = data
  } catch (error) {
    console.error('Error al cargar las categorías:', error)
  }
}

onMounted(() => {
  fetchCategorias()
})
</script> 