<template>
  <div class="max-w-7xl mx-auto p-4">
    <div class="grid grid-cols-1 md:grid-cols-2 gap-8">
      <!-- Columna Izquierda: Formulario -->
      <div>
        <div class="bg-white rounded-xl shadow-lg p-6 mb-8">
          <h2 class="text-2xl font-bold text-gray-800 mb-6">Nuevo Producto</h2>
          
          <form @submit.prevent="agregarProducto" class="space-y-6">
            <!-- Primera fila: Imagen del Producto y Previsualización -->
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-2">Imagen del Producto</label>
              <div class="flex flex-col sm:flex-row gap-4 items-center">
                <div class="flex-1 w-full">
                  <div class="flex gap-2">
                    <input 
                      v-model="nuevoProducto.imagen" 
                      type="text" 
                      required 
                      class="flex-1 px-4 py-2 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-colors"
                      placeholder="URL de la imagen"
                    />
                    <button 
                      type="button"
                      @click="isImageModalOpen = true"
                      class="px-4 py-2 bg-gray-100 text-gray-700 rounded-lg hover:bg-gray-200 transition-colors shrink-0"
                    >
                      Buscar
                    </button>
                  </div>
                </div>
                <div v-if="nuevoProducto.imagen" class="flex-shrink-0 relative">
                  <img 
                    :src="getImagenUrl(nuevoProducto.imagen)"
                    alt="Previsualización"
                    class="h-24 w-24 object-contain rounded-lg border border-gray-200 cursor-pointer"
                    @click="openImageModal(nuevoProducto.imagen)"
                  />
                  <button 
                    type="button" 
                    @click="openCropModal"
                    class="absolute -bottom-2 -right-2 w-8 h-8 bg-green-600 text-white rounded-full hover:bg-green-700 transition-colors flex items-center justify-center shadow-lg"
                    title="Recortar imagen"
                  >
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" d="M6 3v12a3 3 0 003 3h12M18 21V9a3 3 0 00-3-3H3" />
                    </svg>
                  </button>
                </div>
              </div>
            </div>

            <!-- Segunda fila: Nombre y Marca -->
            <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-2">Nombre del Producto</label>
                <input 
                  v-model="nuevoProducto.nombre" 
                  type="text" 
                  required 
                  class="w-full px-4 py-2 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-colors"
                  placeholder="Ej: Leche Deslactosada"
                />
              </div>
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-2">Marca</label>
                <input 
                  v-model="nuevoProducto.marca" 
                  type="text" 
                  required 
                  class="w-full px-4 py-2 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-colors"
                  placeholder="Ej: Santa Clara"
                />
              </div>
            </div>

            <!-- Tercera fila: Porción y Categoría -->
            <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-2">Porción</label>
                <input 
                  v-model="nuevoProducto.porcion" 
                  type="text" 
                  required 
                  class="w-full px-4 py-2 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-colors"
                  placeholder="Ej: 100 ml"
                />
              </div>
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-2">Categoría</label>
                <div>
                <select 
                  v-model="nuevoProducto.categoria_id" 
                  required 
                  class="w-full px-4 py-2 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-colors"
                    @change="handleCategoriaChange"
                >
                  <option value="">Seleccione una categoría</option>
                  <option v-for="categoria in categorias" :key="categoria.id" :value="categoria.id">
                    {{ categoria.nombre }}
                  </option>
                    <option value="__new__">+ Crear nueva categoría...</option>
                </select>
                  <div v-if="String(nuevoProducto.categoria_id) === '__new__'" class="mt-2">
                    <div class="relative">
                      <input 
                        v-model="nuevaCategoria" 
                        type="text" 
                        placeholder="Nombre de la nueva categoría" 
                        class="w-full px-4 py-2 pr-12 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-colors"
                        @blur="resetNuevaCategoria"
                        ref="inputNuevaCategoria"
                      />
                      <button 
                        type="button" 
                        @click="crearCategoria" 
                        class="absolute right-2 top-1/2 transform -translate-y-1/2 w-8 h-8 bg-blue-600 text-white rounded-full hover:bg-blue-700 transition-colors flex items-center justify-center"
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

            <!-- Cuarta fila: Valores Nutricionales -->
            <div class="grid grid-cols-2 md:grid-cols-4 gap-6">
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-2">Calorías</label>
                <input 
                  v-model.number="nuevoProducto.calorias" 
                  type="number" 
                  required 
                  class="w-full px-4 py-2 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-colors"
                  placeholder="0"
                />
              </div>
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-2">Proteínas (g)</label>
                <input 
                  v-model.number="nuevoProducto.proteinas" 
                  type="number" 
                  required 
                  class="w-full px-4 py-2 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-colors"
                  placeholder="0"
                />
              </div>
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-2">Carbohidratos (g)</label>
                <input 
                  v-model.number="nuevoProducto.carbohidratos" 
                  type="number" 
                  required 
                  class="w-full px-4 py-2 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-colors"
                  placeholder="0"
                />
              </div>
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-2">Grasas (g)</label>
                <input 
                  v-model.number="nuevoProducto.grasas" 
                  type="number" 
                  required 
                  class="w-full px-4 py-2 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-colors"
                  placeholder="0"
                />
              </div>
            </div>

            <!-- Quinta fila: Fibra -->
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-2">Fibra (g)</label>
              <input 
                v-model.number="nuevoProducto.fibra" 
                type="number" 
                class="w-full px-4 py-2 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-colors"
                placeholder="0"
              />
            </div>

            <!-- Botón de Agregar -->
            <div class="flex justify-end">
              <button 
                type="submit"
                class="px-6 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors focus:ring-2 focus:ring-blue-500 focus:ring-offset-2"
              >
                Agregar a la Lista
              </button>
            </div>
          </form>
        </div>
      </div>

      <!-- Columna Derecha: Tabla -->
      <div>
        <div v-if="productos.length > 0" class="bg-white rounded-xl shadow-lg p-6">
          <div class="flex justify-between items-center mb-6">
            <h2 class="text-2xl font-bold text-gray-800">Productos a Registrar</h2>
            <span class="text-sm text-gray-500">{{ productos.length }} productos en la lista</span>
          </div>

          <div class="overflow-x-auto">
            <table class="min-w-full divide-y divide-gray-200">
              <thead class="bg-gray-50">
                <tr>
                  <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Imagen</th>
                  <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Nombre</th>
                  <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Marca</th>
                  <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Porción</th>
                  <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Calorías</th>
                  <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Categoría</th>
                  <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Acciones</th>
                </tr>
              </thead>
              <tbody class="bg-white divide-y divide-gray-200">
                <tr v-for="(producto, index) in productos" :key="index" class="hover:bg-gray-50">
                  <td class="px-6 py-4 whitespace-nowrap">
                    <img 
                      :src="getImagenUrl(producto.imagen || 'https://via.placeholder.com/50')" 
                      :alt="producto.nombre"
                      class="h-12 w-12 object-contain rounded-lg"
                    />
                  </td>
                  <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">{{ producto.nombre }}</td>
                  <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">{{ producto.marca }}</td>
                  <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">{{ producto.porcion }}</td>
                  <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">{{ producto.calorias }} kcal</td>
                  <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">{{ getCategoriaNombre(producto.categoria_id) }}</td>
                  <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                    <button 
                      @click="eliminarProducto(index)"
                      class="text-red-600 hover:text-red-900 transition-colors"
                    >
                      Eliminar
                    </button>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>

          <!-- Botón de Guardar -->
          <div class="mt-6 flex justify-end">
            <button 
              @click="enviarProductos"
              class="px-6 py-3 bg-green-600 text-white rounded-lg hover:bg-green-700 transition-colors focus:ring-2 focus:ring-green-500 focus:ring-offset-2"
            >
              Guardar Productos
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Image Upload Modal -->
    <ImageUploadModal 
      :is-open="isImageModalOpen"
      @update:is-open="isImageModalOpen = $event"
      @image-selected="handleImageSelected"
    />

    <!-- Image Crop Modal -->
    <ImageCropModal 
      :key="cropModalKey"
      :isOpen="isCropModalOpen"
      :initialImage="cropperImage"
      @update:isOpen="isCropModalOpen = $event"
      @imageCropped="handleImageCropped"
    />

    <!-- Modal para ampliar la imagen del producto -->
    <ImageModal 
      :is-open="isProductImageModalOpen" 
      :image-src="currentProductImageSrc"
      @close="closeProductImageModal"
    />
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue';
import ImageUploadModal from './ImageUploadModal.vue';
import ImageModal from './ImageModal.vue'; // Importar el componente ImageModal
import ImageCropModal from './ImageCropModal.vue'; // Importar el componente ImageCropModal
import { apiEndpoints } from '../config/api';

interface Producto {
  nombre: string;
  marca: string;
  porcion: string;
  calorias: number;
  proteinas: number;
  carbohidratos: number;
  grasas: number;
  fibra: number;
  imagen: string;
  categoria_id: number;
}

interface Categoria {
  id: number;
  nombre: string;
}

const productos = ref<Producto[]>([]);
const categorias = ref<Categoria[]>([]);
const isImageModalOpen = ref(false); // Para el modal de selección de imagen

// Nuevos estados para el modal de ampliación de imagen de producto
const isProductImageModalOpen = ref(false);
const currentProductImageSrc = ref('');

// Nuevo estado para el modal de recorte de imagen
const isCropModalOpen = ref(false);
const croppedImageSrc = ref('');
const cropModalKey = ref(0);
const cropperImage = ref('');

async function urlToBase64(url: string): Promise<string> {
  const response = await fetch(url);
  const blob = await response.blob();
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onloadend = () => resolve(reader.result as string);
    reader.onerror = reject;
    reader.readAsDataURL(blob);
  });
}

function getImagenUrl(path: string) {
  if (!path) return '';
  if (path.startsWith('http')) return path;
  return `http://localhost:8001${path}`;
}

const nuevoProducto = ref<Producto>({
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
});

const nuevaCategoria = ref('');
const inputNuevaCategoria = ref<HTMLInputElement | null>(null);

const agregarProducto = () => {
  productos.value.push({ ...nuevoProducto.value });
  nuevoProducto.value = {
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
  };
  nuevaCategoria.value = '';
  if (inputNuevaCategoria.value) {
    inputNuevaCategoria.value.blur();
  }
};

const eliminarProducto = (index: number) => {
  productos.value.splice(index, 1);
};

const getCategoriaNombre = (categoriaId: number) => {
  const categoria = categorias.value.find(c => c.id === categoriaId);
  return categoria ? categoria.nombre : 'Desconocida';
};

// Funciones para el modal de ampliación de imagen de producto
const openImageModal = (src: string) => {
  currentProductImageSrc.value = src;
  isProductImageModalOpen.value = true;
};

const closeProductImageModal = () => {
  isProductImageModalOpen.value = false;
  currentProductImageSrc.value = '';
};

const handleImageSelected = async (payload: { type: string; data: File | string }) => {
  if (payload.type === 'file') {
    const formData = new FormData();
    formData.append('file', payload.data as File);

    try {
      const response = await fetch(apiEndpoints.upload.image(), {
        method: 'POST',
        body: formData,
      });

      if (response.ok) {
        const result = await response.json();
        nuevoProducto.value.imagen = result.url; // Asume que el backend devuelve { url: '...' }
      } else {
        alert('Error al subir la imagen.');
        console.error('Error uploading image:', await response.text());
      }
    } catch (error) {
      console.error('Error al conectar con el servidor de subida de imágenes:', error);
      alert('Error al subir la imagen.');
    }
  } else if (payload.type === 'url') {
    nuevoProducto.value.imagen = payload.data as string;
  }
};

const handleImageCropped = async (payload: { type: string; data: File | string }) => {
  if (payload.type === 'file') {
    const formData = new FormData();
    formData.append('file', payload.data as File);

    try {
      const response = await fetch(apiEndpoints.upload.image(), {
        method: 'POST',
        body: formData,
      });

      if (response.ok) {
        const result = await response.json();
        let url = result.url;
        if (url.startsWith('http') && url.includes('nutri-backend.fly.dev')) {
          const idx = url.indexOf('/static/');
          if (idx !== -1) {
            url = url.substring(idx);
          }
        }
        nuevoProducto.value.imagen = url;
      } else {
        alert('Error al subir la imagen recortada.');
        console.error('Error uploading cropped image:', await response.text());
      }
    } catch (error) {
      console.error('Error al conectar con el servidor de subida de imágenes:', error);
      alert('Error al subir la imagen recortada.');
    }
  }
};

const handleCategoriaChange = () => {
  if (String(nuevoProducto.value.categoria_id) === '__new__') {
    // Mover el foco al input de nueva categoría después de que Vue actualice el DOM
    setTimeout(() => {
      inputNuevaCategoria.value?.focus()
    }, 0)
  }
};

const resetNuevaCategoria = () => {
  if (String(nuevoProducto.value.categoria_id) === '__new__') {
    nuevoProducto.value.categoria_id = 0;
  }
  nuevaCategoria.value = '';
};

const crearCategoria = async () => {
  if (!nuevaCategoria.value.trim()) return;
  try {
    const response = await fetch(apiEndpoints.categorias.list(), {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ nombre: nuevaCategoria.value.trim() }),
    });

    if (response.ok) {
      const result = await response.json();
      categorias.value.push(result);
      nuevoProducto.value.categoria_id = result.id;
      nuevaCategoria.value = '';
    } else {
      alert('Error al crear la nueva categoría.');
      console.error('Error creating new category:', await response.text());
    }
  } catch (error) {
    console.error('Error al conectar con el servidor para crear categoría:', error);
    alert('Error al crear la nueva categoría.');
  }
};

const enviarProductos = async () => {
  if (productos.value.length === 0) {
    alert('No hay productos para guardar');
    return;
  }

  try {
    const response = await fetch(apiEndpoints.alimentos.bulk(), {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(productos.value),
    });
    
    if (response.ok) {
      alert('Productos guardados con éxito');
      productos.value = [];
    } else {
      alert('Error al guardar los productos');
    }
  } catch (error) {
    console.error('Error:', error);
    alert('Error al guardar los productos');
  }
};

const openCropModal = async () => {
  if (nuevoProducto.value.imagen && !nuevoProducto.value.imagen.startsWith('data:')) {
    cropperImage.value = await urlToBase64(nuevoProducto.value.imagen);
  } else {
    cropperImage.value = nuevoProducto.value.imagen;
  }
  cropModalKey.value++;
  isCropModalOpen.value = true;
};

onMounted(async () => {
  try {
    const response = await fetch(apiEndpoints.categorias.list());
    categorias.value = await response.json();
  } catch (error) {
    console.error('Error al cargar categorías:', error);
  }
});
</script> 