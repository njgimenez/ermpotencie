<template>
  <div class="container mx-auto px-4 py-8">
    <h1 class="text-3xl font-bold text-center mb-4">Guía de Alimentos</h1>
    <h5 class="text-xl text-center mb-8">Información nutricional de alimentos</h5>

    <!-- Buscador -->
    <div class="max-w-2xl mx-auto mb-8">
      <div class="flex gap-2">
        <input
          v-model="searchQuery"
          type="text"
          placeholder="Buscar alimento..."
          class="flex-1 px-4 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-500"
          @keyup.enter="searchAlimentos"
        />
        <button
          @click="searchAlimentos"
          class="px-6 py-2 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-indigo-500"
        >
          Buscar
        </button>
      </div>
    </div>

    <!-- Contenido principal -->
    <div class="grid grid-cols-1 md:grid-cols-4 gap-8">
      <!-- Categorías -->
      <div class="md:col-span-1">
        <div class="bg-white rounded-lg shadow p-4">
          <h2 class="text-xl font-semibold mb-4">Categorías</h2>
          <div class="space-y-2">
            <button
              v-for="categoria in categorias"
              :key="categoria.id"
              @click="selectCategoria(categoria)"
              class="w-full text-left px-4 py-2 rounded hover:bg-gray-100 focus:outline-none focus:ring-2 focus:ring-indigo-500"
              :class="{ 'bg-indigo-50': selectedCategoria?.id === categoria.id }"
            >
              {{ categoria.nombre }}
            </button>
          </div>
        </div>
      </div>

      <!-- Lista de alimentos -->
      <div class="md:col-span-3">
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          <div
            v-for="alimento in alimentos"
            :key="alimento.id"
            class="bg-white rounded-lg shadow p-4 hover:shadow-lg transition-shadow"
          >
            <h3 class="text-lg font-semibold mb-2">{{ alimento.nombre }}</h3>
            <div class="space-y-1 text-sm text-gray-600">
              <p><span class="font-medium">Porción:</span> {{ alimento.porcion }}</p>
              <p><span class="font-medium">Calorías:</span> {{ alimento.calorias }} kcal</p>
              <p><span class="font-medium">Proteínas:</span> {{ alimento.proteinas }}g</p>
              <p><span class="font-medium">Carbohidratos:</span> {{ alimento.carbohidratos }}g</p>
              <p><span class="font-medium">Grasas:</span> {{ alimento.grasas }}g</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from 'axios'
import { apiEndpoints } from '../config/api'

interface Categoria {
  id: number
  nombre: string
}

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

const categorias = ref<Categoria[]>([])
const alimentos = ref<Alimento[]>([])
const selectedCategoria = ref<Categoria | null>(null)
const searchQuery = ref('')

const fetchCategorias = async () => {
  try {
    const response = await axios.get(apiEndpoints.categorias.list())
    categorias.value = response.data
  } catch (error) {
    console.error('Error al cargar categorías:', error)
  }
}

const fetchAlimentos = async () => {
  try {
    const response = await axios.get(apiEndpoints.alimentos.list())
    alimentos.value = response.data
  } catch (error) {
    console.error('Error al cargar alimentos:', error)
  }
}

const selectCategoria = async (categoria: Categoria) => {
  selectedCategoria.value = categoria
  try {
    const response = await axios.get(apiEndpoints.alimentos.byCategory(categoria.id))
    alimentos.value = response.data
  } catch (error) {
    console.error('Error al cargar alimentos por categoría:', error)
  }
}

const searchAlimentos = async () => {
  if (!searchQuery.value) {
    await fetchAlimentos()
    return
  }
  
  try {
    const response = await axios.get(apiEndpoints.alimentos.list())
    alimentos.value = response.data.filter((alimento: Alimento) =>
      alimento.nombre.toLowerCase().includes(searchQuery.value.toLowerCase())
    )
  } catch (error) {
    console.error('Error al buscar alimentos:', error)
  }
}

onMounted(() => {
  fetchCategorias()
  fetchAlimentos()
})
</script> 