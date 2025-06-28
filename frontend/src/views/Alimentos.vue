<template>
  <div class="container mx-auto px-4 py-8">
    <h1 class="text-3xl font-bold mb-6">Alimentos</h1>
    <div class="bg-white rounded-lg shadow-md p-6">
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        <div v-for="alimento in alimentos" :key="alimento.id" class="border rounded-lg p-4">
          <h3 class="text-xl font-semibold mb-2">{{ alimento.nombre }}</h3>
          <p class="text-gray-600 mb-2">Porción: {{ alimento.porcion }}</p>
          <div class="grid grid-cols-2 gap-2 text-sm">
            <div>Calorías: {{ alimento.calorias }}</div>
            <div>Proteínas: {{ alimento.proteinas }}g</div>
            <div>Carbohidratos: {{ alimento.carbohidratos }}g</div>
            <div>Grasas: {{ alimento.grasas }}g</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { apiEndpoints } from '../config/api'

interface Alimento {
  id: number
  nombre: string
  porcion: string
  calorias: number
  proteinas: number
  carbohidratos: number
  grasas: number
  categoria_id: number
}

const alimentos = ref<Alimento[]>([])

const fetchAlimentos = async () => {
  try {
    const response = await fetch(apiEndpoints.alimentos.list())
    const data = await response.json()
    alimentos.value = data
  } catch (error) {
    console.error('Error al cargar los alimentos:', error)
  }
}

onMounted(() => {
  fetchAlimentos()
})
</script> 