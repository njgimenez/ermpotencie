<template>
  <div class="container mx-auto px-4 py-8">
    <h1 class="text-3xl font-bold text-[#9E693E] mb-6">Agregar Nueva Entrada de Blog</h1>

    <div class="flex gap-6">
      <!-- Columna principal del formulario -->
      <div class="flex-1">
        <form @submit.prevent="submitPost" class="bg-white p-6 rounded-lg shadow-md">
          <!-- Título -->
          <div class="mb-6">
            <label for="title" class="block text-gray-700 text-sm font-bold mb-2">Título:</label>
            <input
              type="text"
              id="title"
              v-model="newPost.title"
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
              v-model="newPost.excerpt"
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
                v-model="newPost.image"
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
            <div v-if="newPost.image" class="mt-3">
              <img 
                :src="newPost.image" 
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
                {{ newPost.status === 'published' ? 'Publicar' : 'Programar' }}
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
              v-model="newPost.status"
              class="w-full border rounded py-2 px-3 text-gray-700 focus:outline-none focus:shadow-outline"
            >
              <option value="draft">Borrador</option>
              <option value="published">Publicado</option>
              <option value="scheduled">Programado</option>
            </select>
          </div>

          <!-- Programación de publicación -->
          <div v-if="newPost.status === 'scheduled'" class="mb-6">
            <label class="block text-gray-700 text-sm font-bold mb-2">Fecha de Publicación:</label>
            <input
              type="datetime-local"
              v-model="newPost.publishDate"
              class="w-full border rounded py-2 px-3 text-gray-700 focus:outline-none focus:shadow-outline"
            />
          </div>

          <!-- Categoría -->
          <div class="mb-6">
            <label class="block text-gray-700 text-sm font-bold mb-2">Categoría:</label>
            <input type="text" v-model="filtroCategoria" placeholder="Filtrar categorías..." class="mb-2 w-full border rounded py-2 px-3 text-gray-700 focus:outline-none focus:shadow-outline text-sm" />
            <div class="flex flex-col gap-1 max-h-32 overflow-y-auto mb-2">
              <label v-for="cat in categoriasFiltradas" :key="cat.id" class="flex items-center gap-2">
                <input type="radio" :value="cat.id" v-model="categoriaSeleccionada" @change="seleccionarCategoria(cat.id)" />
                <span>{{ cat.nombre }}</span>
                <button type="button" @click.prevent="confirmarEliminarCategoria(cat.id)" class="text-red-500 hover:text-red-700 ml-2 text-xs">
                  <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4 inline" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" /></svg>
                </button>
              </label>
            </div>
            <div class="flex gap-2 mt-2">
              <input type="text" v-model="nuevaCategoria" placeholder="Nueva categoría..." class="flex-1 border rounded py-2 px-3 text-gray-700 focus:outline-none focus:shadow-outline text-sm" />
              <button type="button" @click="crearCategoria" class="px-3 py-2 bg-green-500 text-white rounded hover:bg-green-600 transition-colors text-sm">Crear</button>
            </div>
          </div>

          <!-- Etiquetas -->
          <div class="mb-6">
            <label class="block text-gray-700 text-sm font-bold mb-2">Etiquetas:</label>
            <input type="text" v-model="filtroEtiqueta" placeholder="Filtrar etiquetas..." class="mb-2 w-full border rounded py-2 px-3 text-gray-700 focus:outline-none focus:shadow-outline text-sm" />
            <div class="flex flex-wrap gap-2 mb-2 max-h-24 overflow-y-auto">
              <label v-for="tag in etiquetasFiltradas" :key="tag.id" class="flex items-center gap-1 bg-gray-100 px-2 py-1 rounded-full text-xs cursor-pointer">
                <input type="checkbox" :checked="etiquetasSeleccionadas.some(t => t.nombre === tag.nombre)" @change="toggleEtiqueta(tag)" />
                <span>{{ tag.nombre }}</span>
                <button type="button" @click.prevent="confirmarEliminarEtiqueta(tag.id)" class="text-red-500 hover:text-red-700 ml-1">
                  <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4 inline" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" /></svg>
                </button>
              </label>
            </div>
            <div class="flex flex-wrap gap-2 mb-2">
              <span v-for="tag in etiquetasSeleccionadas" :key="tag.nombre" class="bg-blue-100 text-blue-800 px-2 py-1 rounded-full text-xs flex items-center gap-1">
                {{ tag.nombre }}
                <button type="button" @click="toggleEtiqueta(tag)" class="text-blue-600 hover:text-blue-800">×</button>
              </span>
            </div>
            <div class="flex gap-2 mt-2">
              <input type="text" v-model="nuevaEtiqueta" placeholder="Nueva etiqueta..." class="flex-1 border rounded py-2 px-3 text-gray-700 focus:outline-none focus:shadow-outline text-sm" />
              <button type="button" @click="crearEtiqueta" class="px-3 py-2 bg-green-500 text-white rounded hover:bg-green-600 transition-colors text-sm">Crear</button>
            </div>
          </div>

          <!-- Autor -->
          <div class="mb-6">
            <label class="block text-gray-700 text-sm font-bold mb-2">Autor:</label>
            <input
              type="text"
              v-model="newPost.author"
              class="w-full border rounded py-2 px-3 text-gray-700 focus:outline-none focus:shadow-outline"
              placeholder="Nombre del autor"
            />
          </div>

          <!-- SEO -->
          <div class="mb-6">
            <label class="block text-gray-700 text-sm font-bold mb-2">Meta Descripción (SEO):</label>
            <textarea
              v-model="newPost.metaDescription"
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
                  v-model="newPost.featured"
                  class="mr-2"
                />
                <span class="text-sm text-gray-700">Entrada destacada</span>
              </label>
              
              <label class="flex items-center">
                <input
                  type="checkbox"
                  v-model="newPost.allowComments"
                  class="mr-2"
                />
                <span class="text-sm text-gray-700">Permitir comentarios</span>
              </label>
              
              <label class="flex items-center">
                <input
                  type="checkbox"
                  v-model="newPost.pinToTop"
                  class="mr-2"
                />
                <span class="text-sm text-gray-700">Fijar en la parte superior</span>
              </label>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onBeforeUnmount, computed } from 'vue';
import { useRouter } from 'vue-router';
import Quill from 'quill';
import 'quill/dist/quill.snow.css'; // Importa el tema Snow de Quill
import { apiEndpoints } from '../config/api';

const router = useRouter();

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

const newPost = ref({
  title: '',
  excerpt: '',
  image: '',
  content: '', // Campo para el contenido del editor
  status: 'draft' as 'draft' | 'published' | 'scheduled',
  publishDate: '',
  category: '', // Usaremos el nombre de la categoría seleccionada
  tags: [] as {nombre: string}[],
  author: '',
  metaDescription: '',
  featured: false,
  allowComments: true,
  pinToTop: false,
});

const editor = ref<HTMLElement | null>(null);
let quill: Quill | null = null;
const fileInput = ref<HTMLInputElement | null>(null);

onMounted(() => {
  fetchCategorias();
  fetchEtiquetas();
  if (editor.value) {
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

    // Actualiza newPost.content cuando el contenido del editor cambia
    quill.on('text-change', () => {
      newPost.value.content = quill?.root.innerHTML || '';
    });
  }
});

onBeforeUnmount(() => {
  if (quill) {
    quill = null;
  }
});

const submitPost = async () => {
  try {
    console.log('Enviando nueva entrada de blog:', newPost.value);
    
    // Validaciones básicas
    if (!newPost.value.title.trim()) {
      alert('El título es obligatorio');
      return;
    }
    
    if (!newPost.value.content.trim()) {
      alert('El contenido es obligatorio');
      return;
    }
    
    // Preparar datos para el backend
    const postData = {
      title: newPost.value.title.trim(),
      excerpt: newPost.value.excerpt.trim(),
      content: newPost.value.content,
      image_url: newPost.value.image.trim() || null,
      status: newPost.value.status,
      publish_date: newPost.value.status === 'scheduled' && newPost.value.publishDate 
        ? new Date(newPost.value.publishDate).toISOString() 
        : null,
      blog_category_id: categoriaSeleccionada.value,
      tags: etiquetasSeleccionadas.value.map(t => ({ nombre: t.nombre })),
      author_name: newPost.value.author.trim() || null,
      meta_description: newPost.value.metaDescription.trim() || null,
      featured: newPost.value.featured,
      allow_comments: newPost.value.allowComments,
      pin_to_top: newPost.value.pinToTop
    };
    
    // Enviar al backend
    const response = await fetch(`${import.meta.env.VITE_API_URL}/blog/posts`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      },
      body: JSON.stringify(postData)
    });
    
    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.detail || 'Error al crear la entrada del blog');
    }
    
    const createdPost = await response.json();
    console.log('Entrada creada exitosamente:', createdPost);
    
    // Redirigir al blog
    router.push('/blog');
    
  } catch (error: any) {
    console.error('Error al crear la entrada:', error);
    alert(`Error: ${error.message}`);
  }
};

const saveDraft = async () => {
  try {
    newPost.value.status = 'draft';
    console.log('Guardando borrador:', newPost.value);
    
    // Validaciones básicas para borrador
    if (!newPost.value.title.trim()) {
      alert('El título es obligatorio incluso para borradores');
      return;
    }
    
    // Preparar datos para el backend
    const postData = {
      title: newPost.value.title.trim(),
      excerpt: newPost.value.excerpt.trim() || null,
      content: newPost.value.content || '',
      image_url: newPost.value.image.trim() || null,
      status: 'draft',
      blog_category_id: categoriaSeleccionada.value,
      tags: etiquetasSeleccionadas.value.map(t => ({ nombre: t.nombre })),
      author_name: newPost.value.author.trim() || null,
      meta_description: newPost.value.metaDescription.trim() || null,
      featured: newPost.value.featured,
      allow_comments: newPost.value.allowComments,
      pin_to_top: newPost.value.pinToTop
    };
    
    // Enviar al backend
    const response = await fetch(`${import.meta.env.VITE_API_URL}/blog/posts`, {
      method: 'POST',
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
          newPost.value.image = result.url;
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
  newPost.value.image = '';
};

const selectFile = () => {
  if (fileInput.value) {
    fileInput.value.click();
  }
};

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
const fetchEtiquetas = async () => {
  cargandoEtiquetas.value = true;
  try {
    const res = await fetch(`${import.meta.env.VITE_API_URL}/tags/`);
    const data = await res.json();
    etiquetas.value = data;
  } finally {
    cargandoEtiquetas.value = false;
  }
};

// Filtrar categorías y etiquetas
const categoriasFiltradas = computed(() =>
  categorias.value.filter(cat => cat.nombre.toLowerCase().includes(filtroCategoria.value.toLowerCase()))
);
const etiquetasFiltradas = computed(() =>
  etiquetas.value.filter(tag => tag.nombre.toLowerCase().includes(filtroEtiqueta.value.toLowerCase()) && !etiquetasSeleccionadas.value.some(sel => sel.nombre === tag.nombre))
);

// Selección de categoría
const seleccionarCategoria = (catId: number) => {
  categoriaSeleccionada.value = catId;
  const cat = categorias.value.find(c => c.id === catId);
  newPost.value.category = cat ? cat.nombre : '';
};

// Crear nueva categoría
const crearCategoria = async () => {
  if (!nuevaCategoria.value.trim()) return;
  const res = await fetch(`${import.meta.env.VITE_API_URL}/blog/categories`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ nombre: nuevaCategoria.value.trim() })
  });
  if (res.ok) {
    await fetchCategorias();
    nuevaCategoria.value = '';
  }
};
// Eliminar categoría
const eliminarCategoria = async (catId: number) => {
  await fetch(`${import.meta.env.VITE_API_URL}/blog/categories/${catId}`, { method: 'DELETE' });
  await fetchCategorias();
  if (categoriaSeleccionada.value === catId) categoriaSeleccionada.value = null;
};

// Selección de etiquetas
const toggleEtiqueta = (tag: {id?: number, nombre: string}) => {
  if (etiquetasSeleccionadas.value.some(t => t.nombre === tag.nombre)) {
    etiquetasSeleccionadas.value = etiquetasSeleccionadas.value.filter(t => t.nombre !== tag.nombre);
  } else {
    etiquetasSeleccionadas.value.push(tag);
  }
  newPost.value.tags = etiquetasSeleccionadas.value.map(t => ({nombre: t.nombre}));
};
// Crear nueva etiqueta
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
    newPost.value.tags = etiquetasSeleccionadas.value.map(t => ({nombre: t.nombre}));
  }
};
// Eliminar etiqueta
const eliminarEtiqueta = async (tagId: number) => {
  await fetch(`${import.meta.env.VITE_API_URL}/tags/${tagId}`, {
    method: 'DELETE',
    headers: {'Authorization': `Bearer ${localStorage.getItem('token')}`}
  });
  etiquetas.value = etiquetas.value.filter(t => t.id !== tagId);
  etiquetasSeleccionadas.value = etiquetasSeleccionadas.value.filter(t => t.id !== tagId);
  newPost.value.tags = etiquetasSeleccionadas.value.map(t => ({nombre: t.nombre}));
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

<style>
/* Estilos básicos para la integración de Quill */
.ql-editor {
  min-height: 200px;
}
</style> 