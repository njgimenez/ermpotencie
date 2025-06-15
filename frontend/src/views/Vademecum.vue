<template>
  <div class="min-h-screen bg-gray-50">
    <!-- Hero Section -->
    <div class="relative bg-[#9E693E] text-white py-16">
      <div class="absolute inset-0 bg-gradient-to-r from-[#9E693E] to-[#B38B4B] opacity-90"></div>
      <div class="container relative mx-auto px-4">
        <h1 class="text-4xl font-bold mb-4">Guía de Alimentos</h1>
        <p class="text-xl max-w-2xl">Encuentra información nutricional detallada de los alimentos que consumes, con datos verificados por expertos en nutrición.</p>
      </div>
    </div>

    <!-- Contenido principal -->
    <div class="container mx-auto px-4 py-8">
      <!-- Barra de búsqueda y filtros -->
      <div class="bg-white rounded-lg shadow-sm p-6 mb-8">
        <div class="flex flex-col md:flex-row gap-4">
          <!-- Barra de búsqueda -->
          <div class="flex-1">
            <div class="relative">
              <input 
                type="text" 
                v-model="searchQuery"
                placeholder="Buscar alimento..."
                class="input-primary pr-12"
              >
              <button class="absolute right-2 top-1/2 transform -translate-y-1/2">
                <svg class="w-6 h-6 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
                </svg>
              </button>
            </div>
          </div>
          <!-- Filtro de Categoría -->
          <div class="flex gap-4">
            <select v-model="selectedCategory" class="input-primary min-w-[200px]">
              <option value="">Todas las categorías</option>
              <option v-for="categoria in categorias" :key="categoria.id" :value="categoria.id">
                {{ categoria.nombre }}
              </option>
            </select>
          </div>
        </div>
      </div>

      <!-- Mensaje de error -->
      <div v-if="error" class="mb-4 p-4 bg-red-100 text-red-700 rounded-lg">
        {{ error }}
      </div>

      <!-- Lista de alimentos -->
      <div v-if="alimentosPaginados.length === 0 && !error" class="text-center text-gray-500 py-8">
        No se encontraron alimentos que coincidan con la búsqueda.
      </div>
      <div v-else class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 xl:grid-cols-5 gap-6">
        <div v-for="alimento in alimentosPaginados" :key="alimento.id" 
             class="bg-white rounded-lg shadow-sm hover:shadow-md transition-shadow flex flex-col">
          <div class="flex-grow flex flex-col items-center p-4">
            <img 
              :src="alimento.imagen || 'https://via.placeholder.com/100'" 
              alt="Imagen de alimento" 
              class="w-24 h-24 object-contain mb-4 cursor-pointer"
              @click="openImageModal(alimento.imagen || 'https://via.placeholder.com/400')"
            />
            <div class="text-center mb-4">
              <h3 class="text-lg font-semibold text-gray-800">{{ alimento.nombre }}</h3>
              <p class="text-sm text-gray-600">{{ alimento.marca }}</p>
            </div>
            <p class="text-sm text-gray-500 mt-auto">Porción {{ alimento.porcion }}</p>
          </div>
          <div class="bg-[#B38B4B] text-white p-3 flex justify-between items-center rounded-b-lg">
            <span class="font-bold text-lg">{{ alimento.calorias }} KCAL</span>
            <span class="text-sm font-medium">{{ alimento.categoria_nombre }}</span>
          </div>
        </div>
      </div>

      <!-- Paginación -->
      <div v-if="alimentosFiltrados.length > 0" class="flex justify-center mt-8">
        <div class="flex items-center space-x-2">
          <button class="px-4 py-2 border rounded hover:bg-gray-50 disabled:opacity-50" 
                  :disabled="currentPage === 1" @click="currentPage--">
            Anterior
          </button>
          <button v-for="page in totalPages" 
                  :key="page"
                  class="px-4 py-2 border rounded"
                  :class="currentPage === page ? 'bg-[#9E693E] text-white' : 'hover:bg-gray-50'"
                  @click="currentPage = page">
            {{ page }}
          </button>
          <button class="px-4 py-2 border rounded hover:bg-gray-50 disabled:opacity-50"
                  :disabled="currentPage === totalPages" @click="currentPage++">
            Siguiente
          </button>
        </div>
      </div>
    </div>

    <!-- Modal de Imagen -->
    <ImageModal 
      :is-open="isImageModalOpen" 
      :image-src="currentImageSrc"
      @close="closeImageModal"
    />
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import axios from 'axios'
import ImageModal from '../components/ImageModal.vue'

interface Categoria {
  id: number
  nombre: string
}

interface Alimento {
  id: number
  nombre: string
  marca?: string
  porcion: string
  calorias: number
  imagen?: string
  categoria_id: number
  categoria_nombre: string
}

const searchQuery = ref('')
const selectedCategory = ref('')
const alimentos = ref<Alimento[]>([])
const categorias = ref<Categoria[]>([])
const currentPage = ref(1)
const itemsPerPage = 10 
const error = ref('')

// Estados para el modal de imagen
const isImageModalOpen = ref(false)
const currentImageSrc = ref('')

const openImageModal = (src: string) => {
  currentImageSrc.value = src
  isImageModalOpen.value = true
}

const closeImageModal = () => {
  isImageModalOpen.value = false
  currentImageSrc.value = ''
}

const alimentosFiltrados = computed(() => {
  return alimentos.value.filter(alimento => {
    const matchesSearch = alimento.nombre.toLowerCase().includes(searchQuery.value.toLowerCase())
    const matchesCategory = !selectedCategory.value || alimento.categoria_id === parseInt(selectedCategory.value)
    return matchesSearch && matchesCategory
  })
})

const totalPages = computed(() => Math.ceil(alimentosFiltrados.value.length / itemsPerPage))

const alimentosPaginados = computed(() => {
  const start = (currentPage.value - 1) * itemsPerPage
  const end = start + itemsPerPage
  return alimentosFiltrados.value.slice(start, end)
})

const backendBaseUrl = 'http://localhost:8001';

const generateSampleAlimentos = () => {
  const sampleData = [
    { id: 1, nombre: 'Leche Deslactosada', marca: 'Santa Clara', porcion: '100 ml', calorias: 50, imagen: '/static/images/cropped_image_1.png', categoria_id: 1, categoria_nombre: 'Lácteos' },
    { id: 2, nombre: 'Leche Deslactosada Light', marca: 'Santa Clara', porcion: '100 ml', calorias: 36, imagen: '/static/images/cropped_image_2.png', categoria_id: 1, categoria_nombre: 'Lácteos' },
    { id: 3, nombre: 'Leche con Proteína sabor Vainilla', marca: 'LALA', porcion: '100 ml', calorias: 71, imagen: '/static/images/cropped_image_3.png', categoria_id: 1, categoria_nombre: 'Lácteos' },
    { id: 4, nombre: 'Leche Entera Orgánica', marca: 'LALA', porcion: '100 ml', calorias: 58, imagen: '/static/images/cropped_image_4.png', categoria_id: 1, categoria_nombre: 'Lácteos' },
    { id: 5, nombre: 'Leche Semidescremada', marca: 'LALA', porcion: '100 ml', calorias: 46, imagen: '/static/images/cropped_image_5.png', categoria_id: 1, categoria_nombre: 'Lácteos' },
    { id: 6, nombre: 'Leche Fresca Deslactosada', marca: 'LALA', porcion: '100 ml', calorias: 42, imagen: '/static/images/cropped_image_6.png', categoria_id: 1, categoria_nombre: 'Lácteos' },
  ];
  const fullSampleData = [...sampleData];
  while (fullSampleData.length < itemsPerPage) {
    fullSampleData.push(...sampleData.map(item => ({ ...item, id: item.id + fullSampleData.length })));
  }
  return fullSampleData.slice(0, itemsPerPage);
};

const cargarDatos = async () => {
  try {
    error.value = '';
    const [alimentosRes, categoriasRes] = await Promise.all([
      axios.get(`${backendBaseUrl}/alimentos/`),
      axios.get(`${backendBaseUrl}/categorias/`)
    ]);
    alimentos.value = alimentosRes.data.map((item: any) => ({
      ...item,
      marca: item.marca || 'Marca Desconocida',
      imagen: item.imagen
        ? (item.imagen.startsWith('http://') || item.imagen.startsWith('https://')
            ? item.imagen
            : `${backendBaseUrl}${item.imagen}`)
        : 'https://via.placeholder.com/100',
    }));
    categorias.value = categoriasRes.data;

    if (alimentos.value.length === 0) {
      alimentos.value = generateSampleAlimentos();
      error.value = 'No se pudieron cargar datos del servidor. Mostrando datos de ejemplo.';
    }

  } catch (err: any) {
    console.error('Error al cargar datos:', err);
    alimentos.value = generateSampleAlimentos();
    error.value = `Error al cargar datos: ${err.message}. Mostrando datos de ejemplo.`;
  }
};

onMounted(() => {
  cargarDatos();
});
</script>

<style scoped>
.input-primary {
  @apply px-4 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#9E693E] focus:border-transparent;
}
</style> 