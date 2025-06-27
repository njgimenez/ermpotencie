<template>
  <div class="container mx-auto px-4 py-8">
    <!-- Estado de carga -->
    <div v-if="loading" class="flex justify-center items-center py-12">
      <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-primary"></div>
    </div>

    <!-- Error -->
    <div v-else-if="error" class="text-center py-12">
      <div class="text-red-600 text-lg mb-4">{{ error }}</div>
      <router-link to="/blog" class="text-primary hover:underline">
        Volver al blog
      </router-link>
    </div>

    <!-- Contenido del post -->
    <div v-else-if="post" class="w-full flex flex-col md:flex-row gap-8">
      <!-- Contenido principal -->
      <div class="flex-1 order-1 md:order-none">
        <!-- Breadcrumb -->
        <nav class="mb-6">
          <ol class="flex items-center space-x-2 text-sm text-gray-600">
            <li>
              <router-link to="/" class="hover:text-primary">Inicio</router-link>
            </li>
            <li>/</li>
            <li>
              <router-link to="/blog" class="hover:text-primary">Blog</router-link>
            </li>
            <li>/</li>
            <li class="text-gray-800">{{ post.title }}</li>
          </ol>
        </nav>

        <!-- Header del post -->
        <header class="mb-8">
          <!-- Categoría -->
          <div v-if="post.blog_category && post.blog_category.nombre" class="mb-4">
            <span class="inline-block px-3 py-1 bg-primary text-white text-sm font-medium rounded-full">
              {{ post.blog_category.nombre }}
            </span>
          </div>

          <!-- Título -->
          <h1 class="text-4xl font-bold text-gray-900 mb-4 leading-tight">{{ post.title }}</h1>

          <!-- Meta información -->
          <div class="flex flex-wrap items-center gap-4 text-gray-600 mb-6">
            <!-- Fecha -->
            <div class="flex items-center">
              <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z"></path>
              </svg>
              {{ formatDate(post.published_at) }}
            </div>

            <!-- Autor -->
            <div v-if="post.author_name" class="flex items-center">
              <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"></path>
              </svg>
              {{ post.author_name }}
            </div>

            <!-- Tiempo de lectura estimado -->
            <div class="flex items-center">
              <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"></path>
              </svg>
              {{ estimatedReadingTime }} min de lectura
            </div>
          </div>

          <!-- Extracto -->
          <p v-if="post.excerpt" class="text-xl text-gray-700 leading-relaxed mb-6">
            {{ post.excerpt }}
          </p>
        </header>

        <!-- Imagen destacada -->
        <div v-if="post.image_url" class="mb-8">
          <img 
            :src="post.image_url" 
            :alt="post.title"
            class="w-full h-96 object-cover rounded-lg shadow-lg"
            @error="handleImageError"
          />
        </div>

        <!-- Contenido principal -->
        <article class="prose prose-lg max-w-none mb-8">
          <div v-html="formattedContent"></div>
        </article>

        <!-- Etiquetas -->
        <div v-if="post.tags && post.tags.length > 0" class="mb-8">
          <h3 class="text-lg font-semibold text-gray-900 mb-3">Etiquetas:</h3>
          <div class="flex flex-wrap gap-2">
            <span
              v-for="tag in post.tags"
              :key="tag.id || tag.nombre"
              class="px-3 py-1 bg-gray-100 text-gray-700 text-sm rounded-full hover:bg-gray-200 transition-colors"
            >
              {{ tag.nombre }}
            </span>
          </div>
        </div>

        <!-- Información adicional -->
        <div class="bg-gray-50 p-6 rounded-lg mb-8">
          <h3 class="text-lg font-semibold text-gray-900 mb-4">Información del artículo</h3>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm">
            <div>
              <span class="font-medium text-gray-700">Estado:</span>
              <span :class="getStatusClass(post.status)" class="ml-2 px-2 py-1 rounded-full text-xs">
                {{ getStatusText(post.status) }}
              </span>
            </div>
            <div v-if="post.featured">
              <span class="font-medium text-gray-700">Destacado:</span>
              <span class="ml-2 text-green-600">Sí</span>
            </div>
            <div v-if="post.allow_comments !== undefined">
              <span class="font-medium text-gray-700">Comentarios:</span>
              <span class="ml-2">{{ post.allow_comments ? 'Permitidos' : 'Deshabilitados' }}</span>
            </div>
            <div v-if="post.pinned">
              <span class="font-medium text-gray-700">Fijado:</span>
              <span class="ml-2 text-blue-600">Sí</span>
            </div>
          </div>
        </div>

        <!-- Acciones de admin -->
        <div v-if="isAuthenticated && currentUser && currentUser.role === 'admin'" class="flex gap-4 mb-8">
          <button
            @click="editPost"
            class="flex items-center px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 transition-colors"
          >
            <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"></path>
            </svg>
            Editar
          </button>
          <button
            @click="deletePost"
            class="flex items-center px-4 py-2 bg-red-600 text-white rounded-md hover:bg-red-700 transition-colors"
          >
            <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path>
            </svg>
            Eliminar
          </button>
        </div>

        <!-- Navegación -->
        <div class="flex justify-between items-center pt-8 border-t border-gray-200">
          <router-link 
            to="/blog" 
            class="flex items-center text-primary hover:text-primary-dark transition-colors"
          >
            <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 19l-7-7m0 0l7-7m-7 7h18"></path>
            </svg>
            Volver al blog
          </router-link>

          <!-- Compartir -->
          <div class="flex items-center space-x-4">
            <span class="text-gray-600 text-sm">Compartir:</span>
            <button
              @click="shareOnFacebook"
              class="text-blue-600 hover:text-blue-800 transition-colors"
              title="Compartir en Facebook"
            >
              <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                <path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/>
              </svg>
            </button>
            <button
              @click="shareOnTwitter"
              class="text-blue-400 hover:text-blue-600 transition-colors"
              title="Compartir en Twitter"
            >
              <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                <path d="M23.953 4.57a10 10 0 01-2.825.775 4.958 4.958 0 002.163-2.723c-.951.555-2.005.959-3.127 1.184a4.92 4.92 0 00-8.384 4.482C7.69 8.095 4.067 6.13 1.64 3.162a4.822 4.822 0 00-.666 2.475c0 1.71.87 3.213 2.188 4.096a4.904 4.904 0 01-2.228-.616v.06a4.923 4.923 0 003.946 4.827 4.996 4.996 0 01-2.212.085 4.936 4.936 0 004.604 3.417 9.867 9.867 0 01-6.102 2.105c-.39 0-.779-.023-1.17-.067a13.995 13.995 0 007.557 2.209c9.053 0 13.998-7.496 13.998-13.985 0-.21 0-.42-.015-.63A9.935 9.935 0 0024 4.59z"/>
              </svg>
            </button>
            <button
              @click="shareOnLinkedIn"
              class="text-blue-700 hover:text-blue-900 transition-colors"
              title="Compartir en LinkedIn"
            >
              <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                <path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/>
              </svg>
            </button>
          </div>
        </div>
      </div>
      <!-- Barra lateral de últimas entradas -->
      <aside class="w-full md:w-80 flex-shrink-0 order-2 md:order-none">
        <div class="bg-white rounded-lg shadow-md p-4 mb-8">
          <h3 class="text-lg font-semibold text-gray-800 mb-4">Últimas entradas</h3>
          <div v-if="latestPosts.length > 0" class="space-y-4">
            <div v-for="art in latestPosts" :key="art.id" class="flex gap-3 items-center">
              <router-link :to="`/blog/${art.id}`" class="flex gap-3 items-center group">
                <img :src="art.image_url || '/images/default-blog.svg'" :alt="art.title" class="w-16 h-16 object-cover rounded flex-shrink-0 group-hover:opacity-80 transition" />
                <div class="flex-1 min-w-0">
                  <div class="block font-medium text-gray-900 hover:underline line-clamp-2">{{ art.title }}</div>
                  <div class="text-xs text-gray-500">{{ formatDate(art.published_at) }}</div>
                </div>
              </router-link>
            </div>
          </div>
          <div v-else class="text-gray-500 text-sm">No hay otras entradas.</div>
        </div>
      </aside>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useUserStore } from '../stores/userStore'
import { storeToRefs } from 'pinia'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()
const { isAuthenticated, currentUser } = storeToRefs(userStore)

// Estado del componente
const loading = ref(true)
const error = ref('')
const post = ref<any>(null)
const latestPosts = ref<any[]>([])

// Computed properties
const estimatedReadingTime = computed(() => {
  if (!post.value?.content) return 0
  const wordsPerMinute = 200
  const wordCount = post.value.content.split(' ').length
  return Math.ceil(wordCount / wordsPerMinute)
})

const formattedContent = computed(() => {
  if (!post.value?.content) return ''
  // Aquí podrías agregar lógica para formatear el contenido (Markdown, etc.)
  return post.value.content.replace(/\n/g, '<br>')
})

// Cargar post del backend
const loadPost = async () => {
  try {
    loading.value = true
    error.value = ''
    
    const postId = route.params.id
    const response = await fetch(`${import.meta.env.VITE_API_URL}/blog/posts/${postId}`, {
      headers: {
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      }
    })
    
    if (!response.ok) {
      if (response.status === 404) {
        error.value = 'La entrada del blog no fue encontrada'
      } else {
        throw new Error('Error al cargar la entrada del blog')
      }
      return
    }
    
    post.value = await response.json()
    
  } catch (err: any) {
    console.error('Error cargando post:', err)
    error.value = err.message || 'Error al cargar la entrada del blog'
  } finally {
    loading.value = false
  }
}

// Funciones de utilidad
const formatDate = (dateString: string) => {
  if (!dateString) return 'Sin fecha'
  const date = new Date(dateString)
  return date.toLocaleDateString('es-ES', {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit'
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

const getStatusClass = (status: string) => {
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

// Funciones de compartir
const shareOnFacebook = () => {
  const url = encodeURIComponent(window.location.href)
  const text = encodeURIComponent(post.value?.title || '')
  window.open(`https://www.facebook.com/sharer/sharer.php?u=${url}&quote=${text}`, '_blank')
}

const shareOnTwitter = () => {
  const url = encodeURIComponent(window.location.href)
  const text = encodeURIComponent(post.value?.title || '')
  window.open(`https://twitter.com/intent/tweet?url=${url}&text=${text}`, '_blank')
}

const shareOnLinkedIn = () => {
  const url = encodeURIComponent(window.location.href)
  const title = encodeURIComponent(post.value?.title || '')
  const summary = encodeURIComponent(post.value?.excerpt || '')
  window.open(`https://www.linkedin.com/sharing/share-offsite/?url=${url}&title=${title}&summary=${summary}`, '_blank')
}

// Funciones de admin
const editPost = () => {
  router.push(`/blog/edit/${post.value.id}`)
}

const deletePost = async () => {
  if (!confirm('¿Estás seguro de que quieres eliminar esta entrada?')) {
    return
  }
  
  try {
    const response = await fetch(`${import.meta.env.VITE_API_URL}/blog/posts/${post.value.id}`, {
      method: 'DELETE',
      headers: {
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      }
    })
    
    if (!response.ok) {
      throw new Error('Error al eliminar la entrada')
    }
    
    // Redirigir al blog
    router.push('/blog')
    
  } catch (err: any) {
    console.error('Error eliminando post:', err)
    alert(`Error: ${err.message}`)
  }
}

const loadLatestPosts = async () => {
  try {
    const response = await fetch(`${import.meta.env.VITE_API_URL}/blog/posts?limit=4&published_only=true`, {
      headers: {
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      }
    })
    if (response.ok) {
      const data = await response.json()
      console.log('Últimas entradas recibidas:', data)
      let postsArr = data.posts ? data.posts : data
      // Excluir la entrada actual y tomar hasta 3
      latestPosts.value = postsArr.filter((p: any) => p.id !== post.value?.id).slice(0, 3)
    }
  } catch (e) {
    latestPosts.value = []
  }
}

// Cargar datos al montar el componente
onMounted(() => {
  loadPost()
  loadLatestPosts()
})

watch(
  () => route.params.id,
  () => {
    loadPost()
    loadLatestPosts()
  }
)
</script>

<style scoped>
.prose {
  color: #374151;
  line-height: 1.75;
}

.prose h1, .prose h2, .prose h3, .prose h4, .prose h5, .prose h6 {
  color: #111827;
  font-weight: 600;
  margin-top: 2rem;
  margin-bottom: 1rem;
}

.prose h1 {
  font-size: 2.25rem;
}

.prose h2 {
  font-size: 1.875rem;
}

.prose h3 {
  font-size: 1.5rem;
}

.prose p {
  margin-bottom: 1.5rem;
}

.prose ul, .prose ol {
  margin-bottom: 1.5rem;
  padding-left: 1.5rem;
}

.prose li {
  margin-bottom: 0.5rem;
}

.prose blockquote {
  border-left: 4px solid #9E693E;
  padding-left: 1rem;
  margin: 1.5rem 0;
  font-style: italic;
  color: #6B7280;
}

.prose code {
  background-color: #F3F4F6;
  padding: 0.125rem 0.25rem;
  border-radius: 0.25rem;
  font-size: 0.875rem;
}

.prose pre {
  background-color: #1F2937;
  color: #F9FAFB;
  padding: 1rem;
  border-radius: 0.5rem;
  overflow-x: auto;
  margin: 1.5rem 0;
}
</style> 