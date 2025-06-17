<template>
  <div class="relative">
    <!-- Hero Section -->
    <div class="relative h-[600px] bg-cover bg-center overflow-hidden" style="background-image: url('/images/bgtest.png');">
      <!-- White content area with diagonal cut -->
      <div class="absolute inset-y-0 left-0 w-full lg:w-8/12 bg-white flex items-center"
           style="clip-path: polygon(0 0, 100% 0, 75% 100%, 0% 100%);">
        <div class="max-w-2xl mx-auto py-12 px-4 sm:px-6 md:px-8 lg:py-16 lg:px-10 xl:py-20 lg:text-left">
          <h1 class="text-4xl tracking-tight font-extrabold text-[#9E693E] sm:text-5xl md:text-6xl">
            <span class="block">Bienvenido a</span>
            <span class="block text-[#B38B4B]">Avena</span>
          </h1>
          <p class="mt-3 text-base text-gray-500 sm:mt-5 sm:text-lg md:mt-5 md:text-xl">
            Tu plataforma integral de nutrición y bienestar. Accede a recursos, cursos y herramientas para mejorar tu salud.
          </p>
          <div class="mt-5 sm:mt-8 sm:flex sm:justify-center lg:justify-start">
            <div class="rounded-md shadow">
              <router-link to="/vademecum" class="btn-primary w-full flex items-center justify-center px-8 py-3 border border-transparent text-base font-medium rounded-md md:py-4 md:text-lg md:px-10">
                Explorar Vademécum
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

        <div class="mt-10 grid gap-10 lg:grid-cols-3 lg:gap-x-5 lg:gap-y-12">
          <div v-for="article in latestArticles" :key="article.id" class="flex flex-col rounded-lg shadow-lg overflow-hidden">
            <div class="flex-shrink-0">
              <img class="h-48 w-full object-cover" :src="article.image || '/images/default_blog_image.png'" alt="" />
            </div>
            <div class="flex-1 bg-white p-6 flex flex-col justify-between">
              <div class="flex-1">
                <p class="text-sm font-medium text-[#B38B4B]">
                  <a :href="article.categoryHref" class="hover:underline">
                    {{ article.category }}
                  </a>
                </p>
                <a :href="article.href" class="block mt-2">
                  <p class="text-xl font-semibold text-gray-900">
                    {{ article.title }}
                  </p>
                  <p class="mt-3 text-base text-gray-500">
                    {{ article.description }}
                  </p>
                </a>
              </div>
              <div class="mt-6 flex items-center">
                <div class="ml-3">
                  <p class="text-sm font-medium text-gray-900">
                    <a :href="article.authorHref" class="hover:underline">
                      {{ article.author }}
                    </a>
                  </p>
                  <div class="flex space-x-1 text-sm text-gray-500">
                    <time :datetime="article.datetime">{{ article.date }}</time>
                    <span aria-hidden="true">&middot;</span>
                    <span>{{ article.readingTime }}</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'

interface Article {
  id: number;
  title: string;
  description: string;
  category: string;
  categoryHref: string;
  href: string;
  author: string;
  authorHref: string;
  date: string;
  datetime: string;
  readingTime: string;
  image: string;
}

const features = [
  {
    name: 'Vademécum Nutricional',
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

const latestArticles = ref<Article[]>([
  {
    id: 1,
    title: 'Beneficios de una dieta balanceada',
    description: 'Descubre cómo una alimentación equilibrada puede transformar tu salud y bienestar general. Incluye consejos prácticos para empezar hoy mismo.',
    category: 'Nutrición',
    categoryHref: '#',
    href: '#',
    author: 'Dr. Juan Pérez',
    authorHref: '#',
    date: 'Mar 16, 2024',
    datetime: '2024-03-16',
    readingTime: '5 min',
    image: '/images/bgtest.png',
  },
  {
    id: 2,
    title: 'Guía completa de proteínas vegetales',
    description: 'Explora las mejores fuentes de proteínas de origen vegetal y cómo incorporarlas en tu alimentación diaria para una nutrición óptima.',
    category: 'Alimentos',
    categoryHref: '#',
    href: '#',
    author: 'Lic. Ana Gómez',
    authorHref: '#',
    date: 'Mar 10, 2024',
    datetime: '2024-03-10',
    readingTime: '7 min',
    image: '/images/bgtest.png',
  },
  {
    id: 3,
    title: 'Rutina de ejercicios para principiantes',
    description: 'Inicia tu camino hacia una vida activa con esta sencilla rutina de ejercicios diseñada para quienes recién comienzan. ¡Empieza hoy!',
    category: 'Fitness',
    categoryHref: '#',
    href: '#',
    author: 'Coach Laura Rojas',
    authorHref: '#',
    date: 'Mar 05, 2024',
    datetime: '2024-03-05',
    readingTime: '6 min',
    image: '/images/bgtest.png',
  },
])
</script> 