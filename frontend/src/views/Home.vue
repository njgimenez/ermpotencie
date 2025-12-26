<template>
  <div class="relative">
    <!-- Hero Section -->
    <div class="relative h-[600px] bg-cover bg-center overflow-hidden" style="background-image: url('/images/bgtest.png');">
      <!-- White content area with diagonal cut -->
      <div class="absolute inset-y-0 left-0 w-full lg:w-8/12 bg-white flex items-center"
           style="clip-path: polygon(0 0, 100% 0, 75% 100%, 0% 100%);">
        <div class="max-w-2xl mx-auto py-12 px-4 sm:px-6 md:px-8 lg:py-16 lg:px-10 xl:py-20 lg:text-left">
          <h1 class="text-3xl tracking-tight font-extrabold text-[#9E693E] sm:text-4xl md:text-5xl">
            <span class="block text-[#B38B4B] flex items-center">
              <span class="flex items-baseline">
                Bienvenido a 
                <img src="/images/logo2.png" alt="Avena" class="h-16 w-auto ml-3" />
              </span>
            </span>
          </h1>
          <p class="mt-3 text-base text-gray-500 sm:mt-5 sm:text-lg md:mt-5 md:text-xl">
            Tu plataforma integral de nutrición y bienestar. Accede a recursos y herramientas para mejorar tu salud.
          </p>
          <div class="mt-5 sm:mt-8 sm:flex sm:justify-center lg:justify-start">
            <div class="rounded-md shadow">
              <router-link to="/guia-alimentos" class="btn-primary w-full flex items-center justify-center px-8 py-3 border border-transparent text-base font-medium rounded-md md:py-4 md:text-lg md:px-10">
                Ver Guía de Alimentos
              </router-link>
            </div>
            <div class="mt-3 sm:mt-0 sm:ml-3">
              <router-link to="/blog" class="btn-secondary w-full flex items-center justify-center px-8 py-3 border border-transparent text-base font-medium rounded-md md:py-4 md:text-lg md:px-10">
                Leer Blog
              </router-link>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Features Section -->
    <div class="py-12 bg-white">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="lg:text-center">
          <h2 class="text-base text-[#B38B4B] font-semibold tracking-wide uppercase">Características</h2>
          <p class="mt-2 text-3xl leading-8 font-extrabold tracking-tight text-[#9E693E] sm:text-4xl">
            Todo lo que necesitas para tu bienestar
          </p>
        </div>

        <div class="mt-10">
          <div class="space-y-10 md:space-y-0 md:grid md:grid-cols-2 md:gap-x-8 md:gap-y-10">
            <div v-for="feature in features" :key="feature.name" class="relative">
              <div class="card p-6">
                <h3 class="text-lg leading-6 font-medium text-[#9E693E]">{{ feature.name }}</h3>
                <p class="mt-2 text-base text-gray-500">{{ feature.description }}</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Latest Articles Section -->
    <div class="py-12 bg-gray-50">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="lg:text-center">
          <h2 class="text-base text-[#B38B4B] font-semibold tracking-wide uppercase">Últimos Artículos</h2>
          <p class="mt-2 text-3xl leading-8 font-extrabold tracking-tight text-[#9E693E] sm:text-4xl">
            Mantente informado con nuestras novedades
          </p>
        </div>

        <!-- Estado de carga -->
        <div v-if="loading" class="mt-10 flex justify-center">
          <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-primary"></div>
        </div>

        <!-- Grid de artículos -->
        <div v-else-if="latestArticles.length > 0" class="mt-10 grid gap-10 lg:grid-cols-3 lg:gap-x-5 lg:gap-y-12">
          <div v-for="article in latestArticles" :key="article.id" class="flex flex-col rounded-lg shadow-lg overflow-hidden hover:shadow-xl transition-shadow duration-300">
            <div class="flex-shrink-0">
              <router-link :to="`/blog/${article.id}`">
                <img 
                  class="h-48 w-full object-cover" 
                  :src="article.image_url || '/images/default-blog.svg'" 
                  :alt="article.title"
                  @error="handleImageError"
                />
              </router-link>
            </div>
            <div class="flex-1 bg-white p-6 flex flex-col justify-between">
              <div class="flex-1">
                <p v-if="article.blog_category && article.blog_category.nombre" class="text-sm font-medium text-[#B38B4B]">
                  <router-link :to="`/blog?category=${article.blog_category.nombre}`" class="hover:underline">
                    {{ article.blog_category.nombre }}
                  </router-link>
                </p>
                <router-link :to="`/blog/${article.id}`" class="block mt-2">
                  <p class="text-xl font-semibold text-gray-900 line-clamp-2 hover:underline">
                    {{ article.title }}
                  </p>
                </router-link>
                <p class="mt-3 text-base text-gray-500 line-clamp-3">
                  {{ article.excerpt }}
                </p>
                <!-- Etiquetas -->
                <div v-if="article.tags && article.tags.length > 0" class="mt-2 flex flex-wrap gap-1">
                  <span
                    v-for="tag in article.tags"
                    :key="tag.id || tag.nombre"
                    class="px-2 py-1 text-xs bg-gray-100 text-gray-600 rounded-full"
                  >
                    {{ tag.nombre }}
                  </span>
                </div>
              </div>
              <div class="mt-6 flex items-center">
                <div class="ml-3">
                  <p class="text-sm font-medium text-gray-900">
                    {{ article.author_name || 'Anónimo' }}
                  </p>
                  <div class="flex space-x-1 text-sm text-gray-500">
                    <time :datetime="article.published_at">{{ formatDate(article.published_at) }}</time>
                    <span aria-hidden="true">&middot;</span>
                    <span>{{ estimatedReadingTime(article.content) }} min</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Mensaje cuando no hay artículos -->
        <div v-else class="mt-10 text-center">
          <div class="text-gray-500 text-lg mb-4">
            No hay artículos disponibles en este momento.
          </div>
          <router-link to="/blog" class="text-primary hover:underline">
            Ver todos los artículos
          </router-link>
        </div>

        <!-- Botón para ver más -->
        <div v-if="latestArticles.length > 0" class="mt-10 text-center">
          <router-link to="/blog" class="btn-primary inline-flex items-center px-6 py-3 border border-transparent text-base font-medium rounded-md">
            Ver todos los artículos
            <svg class="ml-2 -mr-1 w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 7l5 5m0 0l-5 5m5-5H6"></path>
            </svg>
          </router-link>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'

interface BlogPost {
  id: number;
  title: string;
  excerpt: string;
  content: string;
  image_url: string | null;
  blog_category?: { id: number; nombre: string } | null;
  tags?: { id?: number; nombre: string }[];
  category?: string | null;
  author_name: string | null;
  published_at: string;
  status: string;
}

const loading = ref(false)
const latestArticles = ref<BlogPost[]>([])

const features = [
  {
    name: 'Guía de Alimentos',
    description: 'Base de datos completa de alimentos con información nutricional detallada.'
  },
  {
    name: 'Blog de Nutrición',
    description: 'Artículos informativos y consejos de expertos en nutrición y salud.'
  },
  {
    name: 'Recursos Educativos',
    description: 'Materiales descargables y guías para mejorar tus conocimientos en nutrición.'
  },
  {
    name: 'Cursos Online',
    description: 'Formación especializada en nutrición y hábitos saludables.'
  }
]

// Cargar las últimas entradas del blog
const loadLatestArticles = async () => {
  try {
    loading.value = true
    
    const response = await fetch(`${import.meta.env.VITE_API_URL}/blog/posts?limit=3&published_only=true`, {
      headers: {
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      }
    })
    
    if (!response.ok) {
      throw new Error('Error al cargar los artículos')
    }
    
    const data = await response.json()
    
    // Manejar la nueva estructura de respuesta del backend
    if (data.posts) {
      latestArticles.value = data.posts
    } else {
      // Fallback para la estructura anterior
      latestArticles.value = data
    }
    
  } catch (error: any) {
    console.error('Error cargando artículos:', error)
    // En caso de error, usar datos de ejemplo
    latestArticles.value = []
  } finally {
    loading.value = false
  }
}

// Formatear fecha
const formatDate = (dateString: string) => {
  if (!dateString) return 'Sin fecha'
  const date = new Date(dateString)
  return date.toLocaleDateString('es-ES', {
    year: 'numeric',
    month: 'short',
    day: 'numeric'
  })
}

// Calcular tiempo de lectura estimado
const estimatedReadingTime = (content: string) => {
  if (!content) return 0
  const wordsPerMinute = 200
  const wordCount = content.split(' ').length
  return Math.ceil(wordCount / wordsPerMinute)
}

// Manejar errores de imagen
const handleImageError = (event: Event) => {
  const target = event.target as HTMLImageElement
  target.src = '/images/default-blog.svg'
}

// Cargar datos al montar el componente
onMounted(() => {
  loadLatestArticles()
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