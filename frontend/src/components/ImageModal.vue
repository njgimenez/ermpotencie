<template>
  <div v-if="isOpen" class="fixed inset-0 z-50 flex items-center justify-center p-4">
    <!-- Overlay con fondo semi-transparente -->
    <div class="fixed inset-0 bg-black bg-opacity-70 transition-opacity" @click="$emit('close')"></div>

    <!-- Contenedor del modal -->
    <div class="relative bg-white rounded-lg shadow-xl overflow-hidden max-w-4xl w-full max-h-[90vh]">
      <!-- Header del modal -->
      <div class="bg-[#1a5f7a] px-6 py-4 flex items-center justify-between">
        <h3 class="text-xl font-semibold text-white">Imagen Ampliada</h3>
        <button @click="$emit('close')" class="text-white hover:text-gray-200">
          <svg class="h-6 w-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
          </svg>
        </button>
      </div>

      <!-- Contenido del modal (imagen) -->
      <div class="p-4 flex justify-center items-center h-full max-h-[calc(90vh-100px)]">
        <img :src="imageSrc" alt="Imagen ampliada" class="w-auto h-auto max-w-[80vw] max-h-[70vh] object-contain block mx-auto" />
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { defineProps, defineEmits } from 'vue'

defineProps<{
  isOpen: boolean
  imageSrc: string
}>()

defineEmits<{
  (e: 'close'): void
}>()
</script> 