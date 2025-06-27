<template>
  <div class="container mx-auto px-4 py-8">
    <h1 class="text-3xl font-bold text-[#9E693E] mb-6">Blog</h1>

    <!-- Botón para agregar nueva entrada (solo para admin) -->
    <div v-if="isAuthenticated && currentUser && currentUser.role === 'admin'" class="flex justify-end mb-6">
      <router-link to="/blog/add" class="bg-primary hover:bg-primary-dark text-white font-bold py-2 px-4 rounded transition-colors">
        Agregar Nueva Entrada
      </router-link>
    </div>

    <!-- Filtros y búsqueda -->
    <div class="bg-white p-4 rounded-lg shadow-md mb-6">
      <div class="flex flex-wrap gap-4 items-center">
        <!-- Búsqueda -->
        <div class="flex-1 min-w-64">
          <input
            v-model="searchQuery"
            type="text"
            placeholder="Buscar entradas..."
            class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
            @input="debounceSearch"
          />
        </div>

        <!-- Filtro por categoría -->
        <div class="min-w-48">
          <select
            v-model="selectedCategory"
            @change="loadPosts"
            class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
          >
            <option value="">Todas las categorías</option>
            <option v-for="category in categories" :key="category" :value="category">
              {{ category }}
            </option>
          </select>
        </div>

        <!-- Filtro por estado (solo admin) -->
        <div v-if="isAuthenticated && currentUser && currentUser.role === 'admin'" class="min-w-48">
          <select
            v-model="selectedStatus"
            @change="loadPosts"
            class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
          >
            <option value="">Todos los estados</option>
            <option value="published">Publicados</option>
            <option value="draft">Borradores</option>
            <option value="scheduled">Programados</option>
          </select>
        </div>

        <!-- Botón de limpiar filtros -->
        <button
          @click="clearFilters"
          class="px-4 py-2 bg-gray-500 text-white rounded-md hover:bg-gray-600 transition-colors"
        >
          Limpiar
        </button>
      </div>
    </div>

    <!-- Estado de carga -->
    <div v-if="loading" class="flex justify-center items-center py-12">
      <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-primary"></div>
    </div>

    <!-- Grid de entradas -->
    <div v-else-if="blogPosts.length > 0" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <div 
        v-for="post in blogPosts" 
        :key="post.id" 
        class="bg-white rounded-lg shadow-md overflow-hidden hover:shadow-lg transition-shadow duration-300"
      >
        <!-- Imagen -->
        <div class="relative">
          <router-link :to="`/blog/${post.id}`">
            <img 
              :src="post.image_url || '/images/default-blog.svg'" 
              :alt="post.title"
              class="w-full h-48 object-cover"
              @error="handleImageError"
            />
          </router-link>
          <!-- Badge de estado (solo admin) -->
          <div v-if="isAuthenticated && currentUser && currentUser.role === 'admin'" class="absolute top-2 right-2">
            <span 
              :class="getStatusBadgeClass(post.status)"
              class="px-2 py-1 text-xs font-semibold rounded-full"
            >
              {{ getStatusText(post.status) }}
            </span>
          </div>
          <!-- Badge destacado -->
          <div v-if="post.featured" class="absolute top-2 left-2">
            <span class="px-2 py-1 text-xs font-semibold rounded-full bg-yellow-500 text-white">
              Destacado
            </span>
          </div>
        </div>

        <!-- Contenido -->
        <div class="p-4">
          <!-- Categoría -->
          <div v-if="post.blog_category && post.blog_category.nombre" class="mb-2">
            <span class="text-sm text-primary font-medium">{{ post.blog_category.nombre }}</span>
          </div>

          <!-- Título -->
          <router-link :to="`/blog/${post.id}`">
            <h2 class="font-bold text-xl mb-2 text-gray-800 line-clamp-2 hover:underline">{{ post.title }}</h2>
          </router-link>

          <!-- Fecha -->
          <p class="text-gray-600 text-sm mb-3">
            {{ formatDate(post.published_at) }}
            <span v-if="post.author_name" class="ml-2">• {{ post.author_name }}</span>
          </p>

          <!-- Extracto -->
          <p class="text-gray-700 text-base mb-4 line-clamp-3">{{ post.excerpt }}</p>

          <!-- Etiquetas -->
          <div v-if="post.tags && post.tags.length > 0" class="mb-4">
            <div class="flex flex-wrap gap-1">
              <span
                v-for="tag in post.tags.slice(0, 3)"
                :key="tag.id || tag.nombre"
                class="px-2 py-1 text-xs bg-gray-100 text-gray-600 rounded-full"
              >
                {{ tag.nombre }}
              </span>
              <span v-if="post.tags.length > 3" class="px-2 py-1 text-xs text-gray-500">
                +{{ post.tags.length - 3 }}
              </span>
            </div>
          </div>

          <!-- Acciones -->
          <div class="flex justify-between items-center">
            <router-link 
              :to="`/blog/${post.id}`" 
              class="text-primary hover:underline font-medium"
            >
              Leer más
            </router-link>
            
            <!-- Acciones de admin -->
            <div v-if="isAuthenticated && currentUser && currentUser.role === 'admin'" class="flex gap-2">
              <button
                @click="editPost(post.id)"
                class="text-blue-600 hover:text-blue-800 text-sm"
              >
                Editar
              </button>
              <button
                @click="deletePost(post.id)"
                class="text-red-600 hover:text-red-800 text-sm"
              >
                Eliminar
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Mensaje de no hay entradas -->
    <div v-else class="text-center py-12">
      <div class="text-gray-500 text-lg mb-4">
        {{ searchQuery || selectedCategory ? 'No se encontraron entradas con los filtros aplicados.' : 'No hay publicaciones en el blog.' }}
      </div>
      <button
        v-if="searchQuery || selectedCategory"
        @click="clearFilters"
        class="text-primary hover:underline"
      >
        Ver todas las entradas
      </button>
    </div>

    <!-- Paginación -->
    <div v-if="totalPages > 1" class="flex justify-center mt-8">
      <div class="flex items-center space-x-2">
        <button 
          @click="changePage(currentPage - 1)"
          :disabled="currentPage === 1"
          class="px-4 py-2 border rounded hover:bg-gray-50 disabled:opacity-50 disabled:cursor-not-allowed"
        >
          Anterior
        </button>
        
        <button 
          v-for="page in visiblePages" 
          :key="page"
          @click="changePage(page)"
          :class="currentPage === page ? 'bg-primary text-white' : 'hover:bg-gray-50'"
          class="px-4 py-2 border rounded"
        >
          {{ page }}
        </button>
        
        <button 
          @click="changePage(currentPage + 1)"
          :disabled="currentPage === totalPages"
          class="px-4 py-2 border rounded hover:bg-gray-50 disabled:opacity-50 disabled:cursor-not-allowed"
        >
          Siguiente
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '../stores/userStore'
import { storeToRefs } from 'pinia'

const router = useRouter()
const userStore = useUserStore()
const { isAuthenticated, currentUser } = storeToRefs(userStore)

// Estado del componente
const loading = ref(false)
const blogPosts = ref<any[]>([])
const categories = ref<string[]>([])
const searchQuery = ref('')
const selectedCategory = ref('')
const selectedStatus = ref('')
const currentPage = ref(1)
const totalPages = ref(1)
const itemsPerPage = 9

// Debounce para búsqueda
let searchTimeout: number

const debounceSearch = () => {
  clearTimeout(searchTimeout)
  searchTimeout = setTimeout(() => {
    currentPage.value = 1
    loadPosts()
  }, 500)
}

// Cargar posts del backend
const loadPosts = async () => {
  try {
    loading.value = true
    
    // Construir URL con parámetros
    const params = new URLSearchParams({
      skip: ((currentPage.value - 1) * itemsPerPage).toString(),
      limit: itemsPerPage.toString(),
      published_only: (!isAuthenticated.value || currentUser.value?.role !== 'admin').toString()
    })
    
    if (selectedCategory.value) {
      params.append('category', selectedCategory.value)
    }
    
    if (selectedStatus.value) {
      params.append('status', selectedStatus.value)
    }
    
    if (searchQuery.value.trim()) {
      params.append('search', searchQuery.value.trim())
    }
    
    const response = await fetch(`${import.meta.env.VITE_API_URL}/blog/posts?${params}`, {
      headers: {
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      }
    })
    
    if (!response.ok) {
      throw new Error('Error al cargar las entradas del blog')
    }
    
    const data = await response.json()
    
    // Manejar la nueva estructura de respuesta del backend
    if (data.posts) {
      blogPosts.value = data.posts
      totalPages.value = Math.ceil(data.total / itemsPerPage)
    } else {
      // Fallback para la estructura anterior
      blogPosts.value = data
      totalPages.value = Math.ceil(data.length / itemsPerPage)
    }
    
  } catch (error: any) {
    console.error('Error cargando posts:', error)
    alert(`Error: ${error.message}`)
  } finally {
    loading.value = false
  }
}

// Cargar categorías
const loadCategories = async () => {
  try {
    const response = await fetch(`${import.meta.env.VITE_API_URL}/blog/categories`)
    if (response.ok) {
      categories.value = await response.json()
    }
  } catch (error) {
    console.error('Error cargando categorías:', error)
  }
}

// Funciones de utilidad
const formatDate = (dateString: string) => {
  if (!dateString) return 'Sin fecha'
  const date = new Date(dateString)
  return date.toLocaleDateString('es-ES', {
    year: 'numeric',
    month: 'long',
    day: 'numeric'
  })
}

const getStatusText = (status: string) => {
  const statusMap: { [key: string]: string } = {
    draft: 'Borrador',
    published: 'Publicado',
    scheduled: 'Programado'
  }
  return statusMap[status] || status
}

const getStatusBadgeClass = (status: string) => {
  const classMap: { [key: string]: string } = {
    draft: 'bg-gray-500 text-white',
    published: 'bg-green-500 text-white',
    scheduled: 'bg-blue-500 text-white'
  }
  return classMap[status] || 'bg-gray-500 text-white'
}

const handleImageError = (event: Event) => {
  const target = event.target as HTMLImageElement
  target.src = '/images/default-blog.svg'
}

// Funciones de paginación
const visiblePages = computed(() => {
  const pages = []
  const start = Math.max(1, currentPage.value - 2)
  const end = Math.min(totalPages.value, currentPage.value + 2)
  
  for (let i = start; i <= end; i++) {
    pages.push(i)
  }
  return pages
})

const changePage = (page: number) => {
  if (page >= 1 && page <= totalPages.value) {
    currentPage.value = page
    loadPosts()
  }
}

// Funciones de filtros
const clearFilters = () => {
  searchQuery.value = ''
  selectedCategory.value = ''
  selectedStatus.value = ''
  currentPage.value = 1
  loadPosts()
}

// Funciones de admin
const editPost = (postId: number) => {
  router.push(`/blog/edit/${postId}`)
}

const deletePost = async (postId: number) => {
  if (!confirm('¿Estás seguro de que quieres eliminar esta entrada?')) {
    return
  }
  
  try {
    const response = await fetch(`${import.meta.env.VITE_API_URL}/blog/posts/${postId}`, {
      method: 'DELETE',
      headers: {
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      }
    })
    
    if (!response.ok) {
      throw new Error('Error al eliminar la entrada')
    }
    
    // Recargar posts
    loadPosts()
    
  } catch (error: any) {
    console.error('Error eliminando post:', error)
    alert(`Error: ${error.message}`)
  }
}

// Cargar datos al montar el componente
onMounted(() => {
  loadPosts()
  loadCategories()
})
</script>

<style scoped>
.line-clamp-2 {
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.line-clamp-3 {
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
</style> 