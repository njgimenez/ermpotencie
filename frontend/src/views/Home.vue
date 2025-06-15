<template>
  <div class="relative">
    <!-- Hero Section -->
    <div class="relative bg-white overflow-hidden">
      <div class="max-w-7xl mx-auto">
        <div class="relative z-10 pb-8 bg-white sm:pb-16 md:pb-20 lg:max-w-2xl lg:w-full lg:pb-28 xl:pb-32">
          <main class="mt-10 mx-auto max-w-7xl px-4 sm:mt-12 sm:px-6 md:mt-16 lg:mt-20 lg:px-8 xl:mt-28">
            <div class="sm:text-center lg:text-left">
              <h1 class="text-4xl tracking-tight font-extrabold text-[#9E693E] sm:text-5xl md:text-6xl">
                <span class="block">Bienvenido a</span>
                <span class="block text-[#B38B4B]">Avena</span>
              </h1>
              <p class="mt-3 text-base text-gray-500 sm:mt-5 sm:text-lg sm:max-w-xl sm:mx-auto md:mt-5 md:text-xl lg:mx-0">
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
          </main>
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
  </div>
</template>

<script setup lang="ts">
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
</script> 