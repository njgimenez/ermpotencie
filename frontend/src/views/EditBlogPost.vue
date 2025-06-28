<template>
  <div class="container mx-auto px-4 py-8">
    <h1 class="text-3xl font-bold text-[#9E693E] mb-6">Editar Entrada de Blog</h1>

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

    <!-- Formulario de edición -->
    <div v-else-if="post" class="flex gap-6">
      <!-- Columna principal del formulario -->
      <div class="flex-1">
        <form @submit.prevent="updatePost" class="bg-white p-6 rounded-lg shadow-md">
          <!-- Título -->
          <div class="mb-6">
            <label for="title" class="block text-gray-700 text-sm font-bold mb-2">Título:</label>
            <input
              type="text"
              id="title"
              v-model="post.title"
              class="shadow appearance-none border rounded w-full py-3 px-4 text-gray-700 leading-tight focus:outline-none focus:shadow-outline text-lg"
              placeholder="Escribe el título de tu entrada..."
              required
            />
          </div>

          <!-- Extracto -->
          <div class="mb-6">
            <label for="excerpt" class="block text-gray-700 text-sm font-bold mb-2">Extracto:</label>
            <textarea
              id="excerpt"
              v-model="post.excerpt"
              rows="3"
              class="shadow appearance-none border rounded w-full py-3 px-4 text-gray-700 leading-tight focus:outline-none focus:shadow-outline"
              placeholder="Breve descripción de la entrada..."
              required
            ></textarea>
          </div>

          <!-- Imagen destacada -->
          <div class="mb-6">
            <label for="image" class="block text-gray-700 text-sm font-bold mb-2">Imagen Destacada:</label>
            <div class="flex gap-2">
              <input
                type="url"
                id="image"
                v-model="post.image_url"
                class="flex-1 shadow appearance-none border rounded py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:shadow-outline"
                placeholder="https://ejemplo.com/imagen.jpg"
              />
              <input
                type="file"
                ref="fileInput"
                @change="handleFileUpload"
                accept="image/*"
                class="hidden"
              />
              <button
                type="button"
                @click="selectFile"
                class="px-4 py-2 bg-blue-500 text-white rounded hover:bg-blue-600 transition-colors"
              >
                Seleccionar
              </button>
            </div>
            <!-- Vista previa de la imagen -->
            <div v-if="post.image_url" class="mt-3">
              <img 
                :src="post.image_url" 
                alt="Vista previa" 
                class="max-w-xs max-h-32 object-cover rounded border"
                @error="handleImageError"
              />
            </div>
          </div>

          <!-- Contenido -->
          <div class="mb-6">
            <label for="content" class="block text-gray-700 text-sm font-bold mb-2">Contenido:</label>
            <div ref="editor" style="height: 400px;"></div>
          </div>

          <!-- Botones de acción -->
          <div class="flex items-center justify-between pt-4 border-t">
            <div class="flex gap-3">
              <button
                type="button"
                @click="saveDraft"
                class="bg-gray-500 hover:bg-gray-600 text-white font-bold py-2 px-4 rounded focus:outline-none focus:shadow-outline transition-colors"
              >
                Guardar Borrador
              </button>
              <button
                type="submit"
                class="bg-primary hover:bg-primary-dark text-white font-bold py-2 px-6 rounded focus:outline-none focus:shadow-outline transition-colors"
              >
                {{ post.status === 'published' ? 'Actualizar' : 'Programar' }}
              </button>
            </div>
            <router-link to="/blog" class="inline-block align-baseline font-bold text-sm text-blue-500 hover:text-blue-800">
              Cancelar
            </router-link>
          </div>
        </form>
      </div>

      <!-- Barra lateral con opciones -->
      <div class="w-80">
        <div class="bg-white p-6 rounded-lg shadow-md sticky top-4">
          <h3 class="text-lg font-semibold text-gray-800 mb-4">Opciones de Publicación</h3>
          
          <!-- Estado de publicación -->
          <div class="mb-6">
            <label class="block text-gray-700 text-sm font-bold mb-2">Estado:</label>
            <select
              v-model="post.status"
              class="w-full border rounded py-2 px-3 text-gray-700 focus:outline-none focus:shadow-outline"
            >
              <option value="draft">Borrador</option>
              <option value="published">Publicado</option>
              <option value="scheduled">Programado</option>
            </select>
          </div>

          <!-- Programación de publicación -->
          <div v-if="post.status === 'scheduled'" class="mb-6">
            <label class="block text-gray-700 text-sm font-bold mb-2">Fecha de Publicación:</label>
            <input
              type="datetime-local"
              v-model="publishDate"
              class="w-full border rounded py-2 px-3 text-gray-700 focus:outline-none focus:shadow-outline"
            />
          </div>

          <!-- Categoría -->
          <div class="mb-6">
            <label class="block text-gray-700 text-sm font-bold mb-2">Categoría:</label>
            <input
              type="text"
              v-model="filtroCategoria"
              placeholder="Filtrar categorías..."
              class="mb-2 w-full border rounded py-2 px-3 text-gray-700 focus:outline-none focus:shadow-outline text-sm"
            />
            <div class="flex flex-col gap-1 max-h-32 overflow-y-auto mb-2">
              <label
                v-for="cat in categoriasFiltradas"
                :key="cat.id"
                class="flex items-center gap-2"
              >
                <input
                  type="radio"
                  :value="cat.id"
                  v-model="categoriaSeleccionada"
                  @change="seleccionarCategoria(cat.id)"
                />
                <span>{{ cat.nombre }}</span>
                <button
                  type="button"
                  @click.prevent="confirmarEliminarCategoria(cat.id)"
                  class="text-red-500 hover:text-red-700 ml-2 text-xs"
                >
                  <svg
                    xmlns="http://www.w3.org/2000/svg"
                    class="h-4 w-4 inline"
                    fill="none"
                    viewBox="0 0 24 24"
                    stroke="currentColor"
                  >
                    <path
                      stroke-linecap="round"
                      stroke-linejoin="round"
                      stroke-width="2"
                      d="M6 18L18 6M6 6l12 12"
                    />
                  </svg>
                </button>
              </label>
            </div>
            <div class="flex gap-2 mt-2">
              <input
                type="text"
                v-model="nuevaCategoria"
                placeholder="Nueva categoría..."
                class="flex-1 border rounded py-2 px-3 text-gray-700 focus:outline-none focus:shadow-outline text-sm"
              />
              <button
                type="button"
                @click="crearCategoria"
                class="px-3 py-2 bg-green-500 text-white rounded hover:bg-green-600 transition-colors text-sm"
              >
                Crear
              </button>
            </div>
          </div>

          <!-- Etiquetas -->
          <div class="mb-6">
            <label class="block text-gray-700 text-sm font-bold mb-2">Etiquetas:</label>
            <input
              type="text"
              v-model="filtroEtiqueta"
              placeholder="Filtrar etiquetas..."
              class="mb-2 w-full border rounded py-2 px-3 text-gray-700 focus:outline-none focus:shadow-outline text-sm"
            />
            <div class="flex flex-wrap gap-2 mb-2 max-h-24 overflow-y-auto">
              <label
                v-for="tag in etiquetasFiltradas"
                :key="tag.id"
                class="flex items-center gap-1 bg-gray-100 px-2 py-1 rounded-full text-xs cursor-pointer"
              >
                <input
                  type="checkbox"
                  :checked="etiquetasSeleccionadas.some((t) => t.nombre === tag.nombre)"
                  @change="toggleEtiqueta(tag)"
                />
                <span>{{ tag.nombre }}</span>
                <button
                  type="button"
                  @click.prevent="confirmarEliminarEtiqueta(tag.id)"
                  class="text-red-500 hover:text-red-700 ml-1"
                >
                  <svg
                    xmlns="http://www.w3.org/2000/svg"
                    class="h-4 w-4 inline"
                    fill="none"
                    viewBox="0 0 24 24"
                    stroke="currentColor"
                  >
                    <path
                      stroke-linecap="round"
                      stroke-linejoin="round"
                      stroke-width="2"
                      d="M6 18L18 6M6 6l12 12"
                    />
                  </svg>
                </button>
              </label>
            </div>
            <div class="flex flex-wrap gap-2 mb-2">
              <span
                v-for="tag in etiquetasSeleccionadas"
                :key="tag.id || tag.nombre"
                class="bg-blue-100 text-blue-800 px-2 py-1 rounded-full text-xs flex items-center gap-1"
              >
                {{ tag.nombre }}
                <button
                  type="button"
                  @click="toggleEtiqueta(tag)"
                  class="text-blue-600 hover:text-blue-800"
                >
                  ×
                </button>
              </span>
            </div>
            <div class="flex gap-2 mt-2">
              <input
                type="text"
                v-model="nuevaEtiqueta"
                placeholder="Nueva etiqueta..."
                class="flex-1 border rounded py-2 px-3 text-gray-700 focus:outline-none focus:shadow-outline text-sm"
              />
              <button
                type="button"
                @click="crearEtiqueta"
                class="px-3 py-2 bg-green-500 text-white rounded hover:bg-green-600 transition-colors text-sm"
              >
                Crear
              </button>
            </div>
          </div>

          <!-- Autor -->
          <div class="mb-6">
            <label class="block text-gray-700 text-sm font-bold mb-2">Autor:</label>
            <input
              type="text"
              v-model="post.author_name"
              class="w-full border rounded py-2 px-3 text-gray-700 focus:outline-none focus:shadow-outline"
              placeholder="Nombre del autor"
            />
          </div>

          <!-- SEO -->
          <div class="mb-6">
            <label class="block text-gray-700 text-sm font-bold mb-2">Meta Descripción (SEO):</label>
            <textarea
              v-model="post.meta_description"
              rows="3"
              class="w-full border rounded py-2 px-3 text-gray-700 focus:outline-none focus:shadow-outline text-sm"
              placeholder="Descripción para motores de búsqueda..."
            ></textarea>
          </div>

          <!-- Opciones avanzadas -->
          <div class="border-t pt-4">
            <h4 class="text-md font-semibold text-gray-800 mb-3">Opciones Avanzadas</h4>
            
            <div class="space-y-3">
              <label class="flex items-center">
                <input
                  type="checkbox"
                  v-model="post.featured"
                  class="mr-2"
                />
                <span class="text-sm text-gray-700">Entrada destacada</span>
              </label>
              
              <label class="flex items-center">
                <input
                  type="checkbox"
                  v-model="post.allow_comments"
                  class="mr-2"
                />
                <span class="text-sm text-gray-700">Permitir comentarios</span>
              </label>
              
              <label class="flex items-center">
                <input
                  type="checkbox"
                  v-model="post.pin_to_top"
                  class="mr-2"
                />
                <span class="text-sm text-gray-700">Fijar en la parte superior</span>
              </label>
            </div>
          </div>

          <!-- Información del post -->
          <div class="border-t pt-4 mt-6">
            <h4 class="text-md font-semibold text-gray-800 mb-3">Información del Post</h4>
            <div class="text-sm text-gray-600 space-y-2">
              <div>
                <span class="font-medium">ID:</span> {{ post.id }}
              </div>
              <div>
                <span class="font-medium">Creado:</span> {{ formatDate(post.last_updated_at) }}
              </div>
              <div v-if="post.published_at">
                <span class="font-medium">Publicado:</span> {{ formatDate(post.published_at) }}
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onBeforeUnmount, computed } from 'vue';
import { useRouter, useRoute } from 'vue-router';
import Quill from 'quill';
import 'quill/dist/quill.snow.css';
import { apiEndpoints } from '../config/api';

const router = useRouter();
const route = useRoute();

// Nuevos estados para categorías y etiquetas
const categorias = ref<{id: number, nombre: string}[]>([]);
const etiquetas = ref<{id: number, nombre: string}[]>([]);
const categoriaSeleccionada = ref<number|null>(null);
const filtroCategoria = ref('');
const filtroEtiqueta = ref('');
const etiquetasSeleccionadas = ref<{id?: number, nombre: string}[]>([]);
const nuevaCategoria = ref('');
const nuevaEtiqueta = ref('');
const cargandoCategorias = ref(false);
const cargandoEtiquetas = ref(false);

const post = ref<any>(null);
const loading = ref(true);
const error = ref('');
const publishDate = ref('');
const editor = ref<HTMLElement | null>(null);
let quill: Quill | null = null;
const fileInput = ref<HTMLInputElement | null>(null);

// Cargar categorías y etiquetas desde la API
const fetchCategorias = async () => {
  cargandoCategorias.value = true;
  try {
    const res = await fetch(`${import.meta.env.VITE_API_URL}/blog/categories`);
    const data = await res.json();
    categorias.value = data;
  } finally {
    cargandoCategorias.value = false;
  }
};
const cargarEtiquetas = async () => {
  cargandoEtiquetas.value = true;
  try {
    const res = await fetch(`${import.meta.env.VITE_API_URL}/tags/`);
    if (res.ok) {
      etiquetas.value = await res.json();
    }
  } finally {
    cargandoEtiquetas.value = false;
  }
};

async function loadPost() {
  loading.value = true;
  try {
    const postId = route.params.id;
    const response = await fetch(`${import.meta.env.VITE_API_URL}/blog/posts/${postId}`);
    if (!response.ok) throw new Error('No se pudo cargar la entrada');
    const data = await response.json();
    post.value = data;
    // Sincronizar categoría seleccionada
    categoriaSeleccionada.value = data.blog_category_id || null;
    // Sincronizar etiquetas seleccionadas
    etiquetasSeleccionadas.value = Array.isArray(data.tags) ? data.tags.map(t => ({ id: t.id, nombre: t.nombre })) : [];
    // Sincronizar fecha de publicación
    publishDate.value = data.publish_date ? data.publish_date.slice(0, 16) : '';
    error.value = '';
  } catch (e: any) {
    error.value = e.message;
  } finally {
    loading.value = false;
  }
}

onMounted(() => {
  fetchCategorias();
  cargarEtiquetas();
  loadPost().then(() => {
    if (post.value && editor.value) {
      quill = new Quill(editor.value, {
        theme: 'snow',
        modules: {
          toolbar: [
            [{ 'header': [1, 2, false] }],
            ['bold', 'italic', 'underline', 'strike'],
            [{ 'list': 'ordered'}, { 'list': 'bullet' }],
            ['link', 'image'],
            ['clean']
          ]
        },
      });

      // Cargar el contenido existente en el editor
      quill.root.innerHTML = post.value.content || '';

      // Actualizar post.content cuando el contenido del editor cambia
      quill.on('text-change', () => {
        post.value.content = quill?.root.innerHTML || '';
      });
    }
  });
});

onBeforeUnmount(() => {
  if (quill) {
    quill = null;
  }
});

const updatePost = async () => {
  try {
    console.log('Actualizando entrada de blog:', post.value);
    
    // Validaciones básicas
    if (!post.value.title.trim()) {
      alert('El título es obligatorio');
      return;
    }
    
    if (!post.value.content.trim()) {
      alert('El contenido es obligatorio');
      return;
    }
    
    // Preparar datos para el backend
    const blogCategoryObj = categoriaSeleccionada.value
      ? (() => {
          const cat = categorias.value.find((c: {id: number, nombre: string}) => c.id === categoriaSeleccionada.value);
          return cat ? { id: cat.id, nombre: cat.nombre } : null;
        })()
      : null;
    const tagsArray = etiquetasSeleccionadas.value.map((t: {id?: number, nombre: string}) =>
      t.id ? { id: t.id, nombre: t.nombre } : { nombre: t.nombre }
    );
    const postData = {
      title: post.value.title.trim(),
      excerpt: post.value.excerpt.trim(),
      content: post.value.content,
      image_url: post.value.image_url?.trim() || null,
      status: post.value.status,
      publish_date: post.value.status === 'scheduled' && publishDate.value 
        ? new Date(publishDate.value).toISOString() 
        : null,
      blog_category_id: categoriaSeleccionada.value,
      tags: tagsArray,
      author_name: post.value.author_name?.trim() || null,
      meta_description: post.value.meta_description?.trim() || null,
      featured: post.value.featured,
      allow_comments: post.value.allow_comments,
      pin_to_top: post.value.pin_to_top,
      category: post.value.category || "",
      blog_category: blogCategoryObj
    };
    
    // Log completo del JSON para depuración
    console.log('JSON enviado al backend:', JSON.stringify(postData, null, 2));
    
    // Enviar al backend
    const response = await fetch(`${import.meta.env.VITE_API_URL}/blog/posts/${post.value.id}`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      },
      body: JSON.stringify(postData)
    });
    
    if (!response.ok) {
      let errorData;
      try {
        errorData = await response.json();
      } catch (e) {
        errorData = await response.text();
      }
      // Mostrar el error real del backend, usando JSON.stringify si es un objeto
      let mensaje = 'Error al actualizar la entrada del blog';
      if (errorData) {
        if (typeof errorData === 'object') {
          if (errorData.detail) {
            if (Array.isArray(errorData.detail)) {
              mensaje = errorData.detail.map((d: any) => d.msg || JSON.stringify(d)).join('\n');
            } else {
              mensaje = errorData.detail;
            }
          } else {
            mensaje = JSON.stringify(errorData);
          }
        } else {
          mensaje = errorData;
        }
      }
      alert(`Error: ${mensaje}`);
      throw new Error(mensaje);
    }
    
    const updatedPost = await response.json();
    console.log('Entrada actualizada exitosamente:', updatedPost);
    
    // Redirigir al blog
    router.push('/blog');
    
  } catch (error: any) {
    console.error('Error al actualizar la entrada:', error);
    alert(`Error: ${error.message}`);
  }
};

const saveDraft = async () => {
  try {
    post.value.status = 'draft';
    console.log('Guardando borrador:', post.value);
    
    // Validaciones básicas para borrador
    if (!post.value.title.trim()) {
      alert('El título es obligatorio incluso para borradores');
      return;
    }
    
    // Preparar datos para el backend
    const blogCategoryObjDraft = categoriaSeleccionada.value
      ? (() => {
          const cat = categorias.value.find((c: {id: number, nombre: string}) => c.id === categoriaSeleccionada.value);
          return cat ? { id: cat.id, nombre: cat.nombre } : null;
        })()
      : null;
    const tagsArrayDraft = etiquetasSeleccionadas.value.map((t: {id?: number, nombre: string}) =>
      t.id ? { id: t.id, nombre: t.nombre } : { nombre: t.nombre }
    );
    const postData = {
      title: post.value.title.trim(),
      excerpt: post.value.excerpt.trim() || null,
      content: post.value.content || '',
      image_url: post.value.image_url?.trim() || null,
      status: 'draft',
      blog_category_id: categoriaSeleccionada.value,
      tags: tagsArrayDraft,
      author_name: post.value.author_name?.trim() || null,
      meta_description: post.value.meta_description?.trim() || null,
      featured: post.value.featured,
      allow_comments: post.value.allow_comments,
      pin_to_top: post.value.pin_to_top,
      category: post.value.category || "",
      blog_category: blogCategoryObjDraft
    };
    
    // Enviar al backend
    const response = await fetch(`${import.meta.env.VITE_API_URL}/blog/posts/${post.value.id}`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      },
      body: JSON.stringify(postData)
    });
    
    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.detail || 'Error al guardar el borrador');
    }
    
    const savedPost = await response.json();
    console.log('Borrador guardado exitosamente:', savedPost);
    
    // Redirigir al blog
    router.push('/blog');
    
  } catch (error: any) {
    console.error('Error al guardar el borrador:', error);
    alert(`Error: ${error.message}`);
  }
};

const handleFileUpload = async (event: Event) => {
  const target = event.target as HTMLInputElement;
  if (target && target.files) {
    const file = target.files[0];
    if (file) {
      const formData = new FormData();
      formData.append('file', file);
      try {
        const response = await fetch(apiEndpoints.upload.image(), {
          method: 'POST',
          body: formData,
        });
        if (response.ok) {
          const result = await response.json();
          post.value.image_url = result.url;
        } else {
          alert('Error al subir la imagen');
        }
      } catch (error) {
        alert('Error al conectar con el servidor de imágenes');
      }
    }
  }
};

const handleImageError = () => {
  post.value.image_url = '';
};

const selectFile = () => {
  if (fileInput.value) {
    fileInput.value.click();
  }
};

const formatDate = (dateString: string) => {
  if (!dateString) return 'Sin fecha';
  const date = new Date(dateString);
  return date.toLocaleDateString('es-ES', {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit'
  });
};

// Filtrar categorías y etiquetas
const categoriasFiltradas = computed(() =>
  categorias.value.filter((cat: {nombre: string}) => cat.nombre.toLowerCase().includes(filtroCategoria.value.toLowerCase()))
);
const etiquetasFiltradas = computed(() =>
  etiquetas.value.filter((tag: {nombre: string}) => tag.nombre.toLowerCase().includes(filtroEtiqueta.value.toLowerCase()) && !etiquetasSeleccionadas.value.some((t: {nombre: string}) => t.nombre === tag.nombre))
);

// Selección de categoría
const seleccionarCategoria = (catId: number) => {
  categoriaSeleccionada.value = catId;
  const cat = categorias.value.find(c => c.id === catId);
  if (post.value) post.value.blog_category_id = cat ? cat.id : null;
};

// Crear nueva categoría
const crearCategoria = async () => {
  if (!nuevaCategoria.value.trim()) return;
  const res = await fetch(`${import.meta.env.VITE_API_URL}/blog/categories`, {
    method: 'POST',
    headers: {'Content-Type': 'application/json' },
    body: JSON.stringify({ nombre: nuevaCategoria.value.trim() })
  });
  if (res.ok) {
    await fetchCategorias();
    nuevaCategoria.value = '';
  }
};
const eliminarCategoria = async (catId: number) => {
  await fetch(`${import.meta.env.VITE_API_URL}/blog/categories/${catId}`, { method: 'DELETE' });
  await fetchCategorias();
  if (categoriaSeleccionada.value === catId) categoriaSeleccionada.value = null;
};

// Selección de etiquetas
const toggleEtiqueta = (tag: {id?: number, nombre: string}) => {
  if (etiquetasSeleccionadas.value.some((t: {nombre: string}) => t.nombre === tag.nombre)) {
    etiquetasSeleccionadas.value = etiquetasSeleccionadas.value.filter(t => t.nombre !== tag.nombre);
  } else {
    etiquetasSeleccionadas.value.push(tag);
  }
  if (post.value) post.value.tags = etiquetasSeleccionadas.value.map((t: {id?: number, nombre: string}) => ({nombre: t.nombre}));
};
const crearEtiqueta = async () => {
  const nombre = nuevaEtiqueta.value.trim();
  if (!nombre) return;
  if (etiquetas.value.some(t => t.nombre.toLowerCase() === nombre.toLowerCase())) return;
  const res = await fetch(`${import.meta.env.VITE_API_URL}/tags/`, {
    method: 'POST',
    headers: {'Content-Type': 'application/json', 'Authorization': `Bearer ${localStorage.getItem('token')}`},
    body: JSON.stringify({nombre})
  });
  if (res.ok) {
    const tag = await res.json();
    etiquetas.value.push(tag);
    etiquetasSeleccionadas.value.push(tag);
    nuevaEtiqueta.value = '';
    if (post.value) post.value.tags = etiquetasSeleccionadas.value.map((t: {id?: number, nombre: string}) => ({nombre: t.nombre}));
  }
};
const eliminarEtiqueta = async (tagId: number) => {
  await fetch(`${import.meta.env.VITE_API_URL}/tags/${tagId}`, {
    method: 'DELETE',
    headers: {'Authorization': `Bearer ${localStorage.getItem('token')}`}
  });
  etiquetas.value = etiquetas.value.filter(t => t.id !== tagId);
  etiquetasSeleccionadas.value = etiquetasSeleccionadas.value.filter(t => t.id !== tagId);
  if (post.value) post.value.tags = etiquetasSeleccionadas.value.map((t: {id?: number, nombre: string}) => ({nombre: t.nombre}));
};

function confirmarEliminarCategoria(catId: number) {
  if (confirm('¿Estás seguro de que deseas eliminar esta categoría?')) {
    eliminarCategoria(catId);
  }
}
function confirmarEliminarEtiqueta(tagId: number) {
  if (confirm('¿Estás seguro de que deseas eliminar esta etiqueta?')) {
    eliminarEtiqueta(tagId);
  }
}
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