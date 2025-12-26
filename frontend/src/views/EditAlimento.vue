<template>
  <div class="min-h-screen bg-gray-50">
    <!-- Header -->
    <div class="relative bg-[#9E693E] text-white py-8">
      <div class="absolute inset-0 bg-gradient-to-r from-[#9E693E] to-[#B38B4B] opacity-90"></div>
      <div class="container relative mx-auto px-4">
        <div class="flex items-center justify-between">
          <div>
            <h1 class="text-3xl font-bold mb-2">Editar Alimento</h1>
            <p class="text-lg opacity-90">Modifica la información del alimento seleccionado</p>
          </div>
          <router-link 
            to="/guia-alimentos" 
            class="bg-white bg-opacity-20 hover:bg-opacity-30 text-white px-4 py-2 rounded-lg transition-colors"
          >
            ← Volver a la Guía de Alimentos
          </router-link>
        </div>
      </div>
    </div>

    <!-- Contenido principal -->
    <div class="container mx-auto px-4 py-8">
      <!-- Estado de carga -->
      <div v-if="loading" class="flex justify-center items-center py-12">
        <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-[#9E693E]"></div>
      </div>

      <!-- Mensaje de error -->
      <div v-else-if="error" class="mb-6 p-4 bg-red-100 text-red-700 rounded-lg">
        {{ error }}
      </div>

      <!-- Formulario de edición -->
      <div v-else-if="alimento" class="max-w-2xl mx-auto">
        <form @submit.prevent="guardarCambios" class="bg-white rounded-lg shadow-sm p-6">
          <!-- Imagen al principio -->
          <div class="mb-6">
            <h2 class="text-xl font-semibold text-[#9E693E] mb-4">Imagen</h2>
            <div class="flex items-center space-x-4">
              <div v-if="form.imagen" class="flex-shrink-0 relative">
                <img 
                  :src="imagenUrl" 
                  alt="Imagen actual" 
                  class="w-24 h-24 object-cover rounded-lg border cursor-zoom-in"
                  @click="openImageModal(imagenUrl)"
                />
                <button 
                  type="button" 
                  @click="showCropModal = true"
                  class="absolute -bottom-2 -right-2 w-8 h-8 bg-green-600 text-white rounded-full hover:bg-green-700 transition-colors flex items-center justify-center shadow-lg"
                  title="Recortar imagen"
                >
                  <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z" />
                  </svg>
                </button>
              </div>
              <button type="button" @click="showImageModal = true" class="px-4 py-2 bg-brand text-white rounded hover:bg-brand-dark transition-colors">Cambiar imagen</button>
            </div>
          </div>

          <ImageUploadModal 
            :isOpen="showImageModal" 
            @update:isOpen="showImageModal = $event" 
            @imageSelected="handleImageSelected"
          />

          <ImageCropModal 
            :isOpen="showCropModal" 
            :initialImage="imagenUrl"
            @update:isOpen="showCropModal = $event" 
            @imageCropped="handleImageCropped"
          />

          <!-- Información básica -->
          <div class="mb-6">
            <h2 class="text-xl font-semibold text-[#9E693E] mb-4">Información Básica</h2>
            
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-2">Nombre *</label>
                <input 
                  v-model="form.nombre" 
                  type="text" 
                  required
                  class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#9E693E]"
                />
              </div>
              
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-2">Marca</label>
                <input 
                  v-model="form.marca" 
                  type="text" 
                  class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#9E693E]"
                />
              </div>
              
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-2">Porción *</label>
                <input 
                  v-model="form.porcion" 
                  type="text" 
                  required
                  placeholder="ej: 100g, 1 taza"
                  class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#9E693E]"
                />
              </div>
              
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-2">Categoría *</label>
                <div>
                  <select 
                    v-model="form.categoria_id" 
                    required
                    class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#9E693E]"
                    @change="handleCategoriaChange"
                  >
                    <option value="">Seleccionar categoría</option>
                    <option v-for="categoria in categorias" :key="categoria.id" :value="categoria.id">
                      {{ categoria.nombre }}
                    </option>
                    <option value="__new__">+ Crear nueva categoría...</option>
                  </select>
                  <div v-if="String(form.categoria_id) === '__new__'" class="mt-2">
                    <div class="relative">
                      <input 
                        v-model="nuevaCategoria" 
                        type="text" 
                        placeholder="Nombre de la nueva categoría" 
                        class="w-full px-3 py-2 pr-12 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#9E693E]"
                        @blur="resetNuevaCategoria"
                        ref="inputNuevaCategoria"
                      />
                      <button 
                        type="button" 
                        @click="crearCategoria" 
                        class="absolute right-2 top-1/2 transform -translate-y-1/2 w-8 h-8 bg-brand text-white rounded-full hover:bg-brand-dark transition-colors flex items-center justify-center"
                        title="Crear categoría"
                      >
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
                        </svg>
                      </button>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- Información nutricional -->
          <div class="mb-6">
            <h2 class="text-xl font-semibold text-[#9E693E] mb-4">Información Nutricional</h2>
            
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-2">Calorías *</label>
                <input 
                  v-model.number="form.calorias" 
                  type="number" 
                  step="0.1"
                  required
                  class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#9E693E]"
                />
              </div>
              
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-2">Proteínas (g)</label>
                <input 
                  v-model.number="form.proteinas" 
                  type="number" 
                  step="0.1"
                  class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#9E693E]"
                />
              </div>
              
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-2">Carbohidratos (g)</label>
                <input 
                  v-model.number="form.carbohidratos" 
                  type="number" 
                  step="0.1"
                  class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#9E693E]"
                />
              </div>
              
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-2">Grasas (g)</label>
                <input 
                  v-model.number="form.grasas" 
                  type="number" 
                  step="0.1"
                  class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#9E693E]"
                />
              </div>
              
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-2">Fibra (g)</label>
                <input 
                  v-model.number="form.fibra" 
                  type="number" 
                  step="0.1"
                  class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-[#9E693E]"
                />
              </div>
            </div>
          </div>

          <!-- Botones de acción -->
          <div class="flex justify-end space-x-4 pt-6 border-t">
            <router-link 
              to="/guia-alimentos" 
              class="px-6 py-2 border border-gray-300 text-gray-700 rounded-md hover:bg-gray-50 transition-colors"
            >
              Cancelar
            </router-link>
            <button 
              type="submit" 
              :disabled="saving"
              class="px-6 py-2 bg-[#9E693E] text-white rounded-md hover:bg-[#B38B4B] transition-colors disabled:opacity-50"
            >
              <span v-if="saving">Guardando...</span>
              <span v-else>Guardar Cambios</span>
            </button>
          </div>
        </form>
      </div>

      <!-- Mensaje de éxito -->
      <div v-if="successMessage" class="fixed top-4 right-4 bg-green-500 text-white px-6 py-3 rounded-lg shadow-lg z-50">
        {{ successMessage }}
      </div>
    </div>

    <ImageModal :isOpen="isImageModalOpen" :imageSrc="modalImageSrc" @close="closeImageModal" />
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import axios from 'axios'
import { API_URL, apiEndpoints } from '../config/api'
import ImageUploadModal from '../components/ImageUploadModal.vue'
import ImageModal from '../components/ImageModal.vue'
import ImageCropModal from '../components/ImageCropModal.vue'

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
  proteinas?: number
  carbohidratos?: number
  grasas?: number
  fibra?: number
  imagen?: string
  categoria_id: number
  categoria_nombre: string
}

const route = useRoute()
const router = useRouter()

const loading = ref(true)
const saving = ref(false)
const error = ref('')
const successMessage = ref('')
const alimento = ref<Alimento | null>(null)
const categorias = ref<Categoria[]>([])

const form = ref({
  nombre: '',
  marca: '',
  porcion: '',
  calorias: 0,
  proteinas: 0,
  carbohidratos: 0,
  grasas: 0,
  fibra: 0,
  imagen: '',
  categoria_id: 0
})

const imagenUrl = computed(() => {
  if (!form.value.imagen) return ''
  if (form.value.imagen.startsWith('http://') || form.value.imagen.startsWith('https://')) {
    return form.value.imagen
  }
  return `${API_URL}${form.value.imagen}`
})

// Computed para mostrar en el input solo el nombre del archivo si es imagen interna
const imagenInput = computed({
  get() {
    if (!form.value.imagen) return ''
    if (form.value.imagen.startsWith('http://') || form.value.imagen.startsWith('https://')) {
      return form.value.imagen
    }
    // Solo el nombre del archivo
    return form.value.imagen.split('/').pop() || ''
  },
  set(val: string) {
    // Si el usuario pega una URL completa, la guardamos tal cual
    if (val.startsWith('http://') || val.startsWith('https://')) {
      form.value.imagen = val
    } else if (val) {
      // Si solo es el nombre, reconstruimos la ruta relativa
      form.value.imagen = `/static/images/${val}`
    } else {
      form.value.imagen = ''
    }
  }
})

const showImageModal = ref(false)
const showCropModal = ref(false)
const isImageModalOpen = ref(false)
const modalImageSrc = ref('')

const openImageModal = (src: string) => {
  modalImageSrc.value = src
  isImageModalOpen.value = true
}
const closeImageModal = () => {
  isImageModalOpen.value = false
  modalImageSrc.value = ''
}

const handleImageSelected = async (payload: { type: string, data: any }) => {
  if (payload.type === 'file') {
    // Subir imagen al backend
    const formData = new FormData()
    formData.append('file', payload.data)
    try {
      const response = await axios.post(`${API_URL}/upload-image/`, formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      })
      // Asume que la respuesta tiene { image_url: '...' }
      form.value.imagen = response.data.image_url
    } catch (err: any) {
      error.value = 'Error al subir la imagen: ' + (err.message || '')
    }
  } else if (payload.type === 'url') {
    form.value.imagen = payload.data
  }
}

const handleImageCropped = async (payload: { type: string, data: any }) => {
  if (payload.type === 'file') {
    // Subir imagen recortada al backend
    const formData = new FormData()
    formData.append('file', payload.data)
    try {
      const response = await axios.post(`${API_URL}/upload-image/`, formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      })
      // Asume que la respuesta tiene { image_url: '...' }
      form.value.imagen = response.data.image_url
    } catch (err: any) {
      error.value = 'Error al subir la imagen recortada: ' + (err.message || '')
    }
  }
}

const cargarAlimento = async () => {
  try {
    const alimentoId = route.params.id
    const response = await axios.get(`${API_URL}/alimentos/${alimentoId}`)
    alimento.value = response.data
    
    // Llenar el formulario con los datos actuales
    if (alimento.value) {
      form.value = {
        nombre: alimento.value.nombre,
        marca: alimento.value.marca || '',
        porcion: alimento.value.porcion,
        calorias: alimento.value.calorias,
        proteinas: alimento.value.proteinas || 0,
        carbohidratos: alimento.value.carbohidratos || 0,
        grasas: alimento.value.grasas || 0,
        fibra: alimento.value.fibra || 0,
        imagen: alimento.value.imagen || '',
        categoria_id: alimento.value.categoria_id
      }
      categoriaAnterior.value = alimento.value.categoria_id
    }
  } catch (err: any) {
    error.value = `Error al cargar el alimento: ${err.message}`
  } finally {
    loading.value = false
  }
}

const cargarCategorias = async () => {
  try {
    const response = await axios.get(apiEndpoints.categorias.list())
    categorias.value = response.data
  } catch (err: any) {
    console.error('Error al cargar categorías:', err)
  }
}

const nuevaCategoria = ref('')
const categoriaAnterior = ref<number>(0)
const inputNuevaCategoria = ref<HTMLInputElement | null>(null)

const handleCategoriaChange = () => {
  if (String(form.value.categoria_id) !== '__new__') {
    nuevaCategoria.value = ''
    categoriaAnterior.value = form.value.categoria_id
  } else {
    // Mover el foco al input de nueva categoría después de que Vue actualice el DOM
    setTimeout(() => {
      inputNuevaCategoria.value?.focus()
    }, 0)
  }
}

const resetNuevaCategoria = () => {
  if (String(form.value.categoria_id) === '__new__') {
    form.value.categoria_id = categoriaAnterior.value;
  }
  nuevaCategoria.value = '';
};

const crearCategoria = async () => {
  if (!nuevaCategoria.value.trim()) return
  try {
    const response = await axios.post(apiEndpoints.categorias.list(), { nombre: nuevaCategoria.value })
    const nueva = response.data
    categorias.value.push(nueva)
    form.value.categoria_id = nueva.id
    nuevaCategoria.value = ''
  } catch (err: any) {
    error.value = 'Error al crear la categoría: ' + (err.message || '')
  }
}

const guardarCambios = async () => {
  try {
    saving.value = true
    error.value = ''
    
    const alimentoId = route.params.id
    const response = await axios.put(`${API_URL}/alimentos/${alimentoId}`, form.value)
    
    successMessage.value = 'Alimento actualizado correctamente'
    
    // Redirigir después de 2 segundos
    setTimeout(() => {
      router.push('/guia-alimentos')
    }, 2000)
    
  } catch (err: any) {
    error.value = `Error al guardar los cambios: ${err.message}`
  } finally {
    saving.value = false
  }
}

onMounted(async () => {
  await Promise.all([cargarAlimento(), cargarCategorias()])
})
</script> 