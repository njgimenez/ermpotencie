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
      <div v-if="alimentosFiltrados.length === 0 && !error" class="text-center text-gray-500 py-8">
        No se encontraron alimentos que coincidan con la búsqueda.
      </div>
      <div v-else class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 xl:grid-cols-5 gap-6">
        <div v-for="(alimento, index) in alimentosFiltrados" :key="alimento.id" 
             class="bg-white rounded-2xl shadow-2xl hover:shadow-3xl transition-all duration-500 flex flex-col relative group overflow-hidden border border-gray-200/50"
             :style="{ animationDelay: `${index * 100}ms` }">
          <!-- Tag de categoría en la esquina superior izquierda -->
          <div class="absolute top-3 left-3 z-20 animate-fade-in-down" :style="{ animationDelay: `${index * 100 + 200}ms` }">
            <span class="px-3 py-1.5 text-xs font-medium bg-amber-500/20 backdrop-blur-md text-amber-800 rounded-full shadow-lg border border-amber-300/50">
              {{ alimento.categoria_nombre }}
            </span>
          </div>
          
          <!-- Overlay de acciones que aparece al hacer hover -->
          <div v-if="isAuthenticated && currentUser && currentUser.role === 'admin'" 
               class="absolute inset-0 bg-black/0 group-hover:bg-black/20 backdrop-blur-sm transition-all duration-500 rounded-2xl z-10 flex items-center justify-center opacity-0 group-hover:opacity-100">
            <div class="flex gap-3 transform translate-y-8 group-hover:translate-y-0 transition-all duration-500">
              <button 
                @click="openImageModal(alimento.imagen || 'https://via.placeholder.com/400')"
                class="p-3 rounded-full shadow-xl text-white bg-gradient-to-r from-green-500/90 to-green-600/90 hover:from-green-600 hover:to-green-700 backdrop-blur-sm transition-all duration-300 transform hover:scale-110 focus:outline-none focus:ring-4 focus:ring-green-300/50"
                title="Ver imagen"
              >
                <svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z" />
                  <path stroke-linecap="round" stroke-linejoin="round" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z" />
                </svg>
              </button>
              <button 
                @click="editarAlimento(alimento.id)"
                class="p-3 rounded-full shadow-xl text-white bg-gradient-to-r from-blue-500/90 to-blue-600/90 hover:from-blue-600 hover:to-blue-700 backdrop-blur-sm transition-all duration-300 transform hover:scale-110 focus:outline-none focus:ring-4 focus:ring-blue-300/50"
                title="Editar alimento"
              >
                <svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" />
                </svg>
              </button>
              <button
                @click="eliminarAlimento(alimento.id)"
                class="p-3 rounded-full shadow-xl text-white bg-gradient-to-r from-red-500/90 to-red-600/90 hover:from-red-600 hover:to-red-700 backdrop-blur-sm transition-all duration-300 transform hover:scale-110 focus:outline-none focus:ring-4 focus:ring-red-300/50"
                title="Eliminar alimento"
              >
                <svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                </svg>
              </button>
            </div>
          </div>
          
          <div class="flex-grow flex flex-col items-center p-4 mt-6 animate-fade-in-up" :style="{ animationDelay: `${index * 100 + 300}ms` }">
            <img 
              :src="alimento.imagen || 'https://via.placeholder.com/100'" 
              alt="Imagen de alimento" 
              class="w-24 h-24 object-contain mb-4 cursor-pointer transition-all duration-300 hover:scale-110 hover:rotate-3"
              @click="openImageModal(alimento.imagen || 'https://via.placeholder.com/400')"
            />
            <div class="text-center mb-4 animate-fade-in-up" :style="{ animationDelay: `${index * 100 + 400}ms` }">
              <h3 class="text-lg font-semibold text-gray-800">{{ alimento.nombre }}</h3>
            </div>
            <p class="text-sm text-gray-600 mt-auto animate-fade-in-up" :style="{ animationDelay: `${index * 100 + 500}ms` }">Porción {{ alimento.porcion }}</p>
          </div>
          
          <!-- Pie de la tarjeta: marca centrada -->
          <div class="bg-gradient-to-r from-[#B38B4B] to-[#9E693E] text-white p-3 flex items-center justify-center rounded-b-2xl animate-fade-in-up" :style="{ animationDelay: `${index * 100 + 600}ms` }">
            <span class="text-sm font-medium">{{ capitalizarPalabras(alimento.marca || 'Sin marca') }}</span>
          </div>
        </div>
      </div>

      <!-- Infinite scroll loader -->
      <div v-if="loading" class="flex justify-center mt-8">
        <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-[#9E693E]"></div>
      </div>

      <!-- Indicador de fin de lista -->
      <div v-if="!loading && !hasMoreItems" class="text-center text-gray-500 py-8">
        <p class="text-lg">Has llegado al final de la lista</p>
        <p class="text-sm">No hay más alimentos para mostrar</p>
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
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'
import ImageModal from '../components/ImageModal.vue'
import { API_URL, apiEndpoints } from '../config/api'
import { useUserStore } from '../stores/userStore'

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
const itemsPerPage = 20 // Aumentado para mejor experiencia de infinite scroll
const error = ref('')
const loading = ref(false)
const hasMoreItems = ref(true)
const isLoadingMore = ref(false)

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

const totalItems = computed(() => alimentosFiltrados.value.length)

// Función para detectar cuando el usuario está cerca del final
const handleScroll = () => {
  if (isLoadingMore.value || !hasMoreItems.value) return
  
  const scrollTop = window.pageYOffset || document.documentElement.scrollTop
  const windowHeight = window.innerHeight
  const documentHeight = document.documentElement.scrollHeight
  
  // Cargar más cuando esté a 200px del final
  if (scrollTop + windowHeight >= documentHeight - 200) {
    loadMoreItems()
  }
}

const loadMoreItems = async () => {
  if (isLoadingMore.value || !hasMoreItems.value) return
  
  isLoadingMore.value = true
  
  try {
    // Simular carga de más datos (en un caso real, harías una petición al servidor)
    await new Promise(resolve => setTimeout(resolve, 500))
    
    const startIndex = alimentos.value.length
    const endIndex = startIndex + itemsPerPage
    
    // Si no hay más datos para cargar
    if (startIndex >= totalItems.value) {
      hasMoreItems.value = false
      return
    }
    
    // En un caso real, aquí cargarías más datos del servidor
    // Por ahora, simulamos que ya tenemos todos los datos
    hasMoreItems.value = false
    
  } catch (err: any) {
    console.error('Error al cargar más elementos:', err)
  } finally {
    isLoadingMore.value = false
  }
}

const generateSampleAlimentos = () => {
  const sampleData = [
    { id: 1, nombre: 'Leche Deslactosada', marca: 'Santa Clara', porcion: '100 ml', calorias: 50, imagen: '/static/images/cropped_image_1.png', categoria_id: 1, categoria_nombre: 'Lácteos' },
    { id: 2, nombre: 'Leche Deslactosada Light', marca: 'Santa Clara', porcion: '100 ml', calorias: 36, imagen: '/static/images/cropped_image_2.png', categoria_id: 1, categoria_nombre: 'Lácteos' },
    { id: 3, nombre: 'Leche con Proteína sabor Vainilla', marca: 'LALA', porcion: '100 ml', calorias: 71, imagen: '/static/images/cropped_image_3.png', categoria_id: 1, categoria_nombre: 'Lácteos' },
    { id: 4, nombre: 'Leche Entera Orgánica', marca: 'LALA', porcion: '100 ml', calorias: 58, imagen: '/static/images/cropped_image_4.png', categoria_id: 1, categoria_nombre: 'Lácteos' },
    { id: 5, nombre: 'Leche Semidescremada', marca: 'LALA', porcion: '100 ml', calorias: 46, imagen: '/static/images/cropped_image_5.png', categoria_id: 1, categoria_nombre: 'Lácteos' },
    { id: 6, nombre: 'Leche Fresca Deslactosada', marca: 'LALA', porcion: '100 ml', calorias: 42, imagen: '/static/images/cropped_image_6.png', categoria_id: 1, categoria_nombre: 'Lácteos' },
  ];
  
  // Generar más datos para simular infinite scroll
  const fullSampleData = [];
  for (let i = 0; i < 50; i++) {
    fullSampleData.push(...sampleData.map(item => ({ 
      ...item, 
      id: item.id + (i * sampleData.length),
      nombre: `${item.nombre} ${i + 1}` 
    })));
  }
  return fullSampleData;
};

const cargarDatos = async () => {
  loading.value = true;
  try {
    error.value = '';
    const [alimentosRes, categoriasRes] = await Promise.all([
      axios.get(apiEndpoints.alimentos.list()),
      axios.get(apiEndpoints.categorias.list())
    ]);
    alimentos.value = alimentosRes.data.map((item: any) => ({
      ...item,
      marca: item.marca || 'Marca Desconocida',
      imagen: item.imagen
        ? (item.imagen.startsWith('http://') || item.imagen.startsWith('https://')
            ? item.imagen
            : `${API_URL}${item.imagen}`)
        : 'https://via.placeholder.com/100',
    }));
    categorias.value = categoriasRes.data;

    if (alimentos.value.length === 0) {
      alimentos.value = generateSampleAlimentos();
      error.value = 'No se pudieron cargar datos del servidor. Mostrando datos de ejemplo.';
    }
    
    hasMoreItems.value = alimentos.value.length > itemsPerPage;

  } catch (err: any) {
    console.error('Error al cargar datos:', err);
    alimentos.value = generateSampleAlimentos();
    error.value = `Error al cargar datos: ${err.message}. Mostrando datos de ejemplo.`;
    hasMoreItems.value = alimentos.value.length > itemsPerPage;
  } finally {
    loading.value = false;
  }
};

const router = useRouter()

const editarAlimento = (id: number) => {
  router.push(`/alimentos/editar/${id}`)
}

const eliminarAlimento = async (id: number) => {
  if (!confirm('¿Estás seguro de que deseas eliminar este alimento? Esta acción no se puede deshacer.')) return;
  try {
    await axios.delete(`${API_URL}/alimentos/${id}`);
    alimentos.value = alimentos.value.filter(a => a.id !== id);
    alert('Alimento eliminado correctamente');
  } catch (err: any) {
    alert('Error al eliminar el alimento: ' + (err.message || ''));
  }
}

const capitalizarPalabras = (texto: string): string => {
  return texto
    .toLowerCase()
    .split(' ')
    .map(palabra => palabra.charAt(0).toUpperCase() + palabra.slice(1))
    .join(' ')
}

const { isAuthenticated, currentUser } = useUserStore();

onMounted(() => {
  cargarDatos();
  window.addEventListener('scroll', handleScroll);
});

onUnmounted(() => {
  window.removeEventListener('scroll', handleScroll);
});
</script>

<style scoped>
.input-primary {
  @apply px-4 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#9E693E] focus:border-transparent;
}

/* Animaciones */
@keyframes fadeInDown {
  from {
    opacity: 0;
    transform: translateY(-20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.animate-fade-in-down {
  animation: fadeInDown 0.5s ease-out;
}

.animate-fade-in-up {
  animation: fadeInUp 0.5s ease-out;
}

/* Sombra 3D para hover */
.hover\:shadow-3xl:hover {
  box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);
}
</style> 