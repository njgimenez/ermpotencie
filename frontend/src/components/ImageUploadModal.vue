<template>
  <div v-if="isOpen" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50">
    <div class="bg-white rounded-lg shadow-xl max-w-lg w-full p-6 relative">
      <h3 class="text-xl font-semibold text-gray-800 mb-4">Seleccionar Imagen</h3>
      
      <!-- Botón de cerrar -->
      <button 
        @click="closeModal"
        class="absolute top-3 right-3 text-gray-400 hover:text-gray-600 transition-colors"
      >
        <svg class="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
        </svg>
      </button>

      <div class="mb-4">
        <label class="block text-sm font-medium text-gray-700 mb-2">Subir desde tu dispositivo</label>
        <input 
          type="file" 
          @change="handleFileUpload" 
          accept="image/*" 
          class="block w-full text-sm text-gray-900 border border-gray-300 rounded-lg cursor-pointer bg-gray-50 focus:outline-none file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-sm file:font-semibold file:bg-blue-50 file:text-blue-700 hover:file:bg-blue-100"
        />
        <p v-if="fileError" class="mt-2 text-sm text-red-600">{{ fileError }}</p>
      </div>

      <div v-if="imagePreview" class="mb-4">
        <label class="block text-sm font-medium text-gray-700 mb-2">Previsualización:</label>
        <img :src="imagePreview" alt="Previsualización de la imagen" class="max-w-full h-auto rounded-lg shadow-md border border-gray-200 object-contain max-h-64 mx-auto" />
      </div>

      <!-- Opciones de URL (si se mantiene) -->
      <div class="mb-6">
        <label class="block text-sm font-medium text-gray-700 mb-2">O usar URL existente</label>
        <input 
          v-model="imageUrlInput" 
          type="text" 
          class="w-full px-4 py-2 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-colors"
          placeholder="https://ejemplo.com/imagen.jpg"
        />
      </div>

      <div class="flex justify-end gap-3">
        <button 
          @click="closeModal"
          class="px-4 py-2 bg-gray-200 text-gray-800 rounded-lg hover:bg-gray-300 transition-colors"
        >
          Cancelar
        </button>
        <button 
          @click="selectImage"
          :disabled="!selectedFile && !imageUrlInput"
          class="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
        >
          Seleccionar
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, watch } from 'vue';

const props = defineProps({
  isOpen: {
    type: Boolean,
    default: false,
  },
});

const emit = defineEmits(['update:isOpen', 'imageSelected']);

const selectedFile = ref<File | null>(null);
const imageUrlInput = ref<string>('');
const imagePreview = ref<string | null>(null);
const fileError = ref<string | null>(null);

watch(() => props.isOpen, (newVal) => {
  if (!newVal) {
    // Reset state when modal closes
    selectedFile.value = null;
    imageUrlInput.value = '';
    imagePreview.value = null;
    fileError.value = null;
  }
});

const handleFileUpload = (event: Event) => {
  const target = event.target as HTMLInputElement;
  if (target.files && target.files[0]) {
    const file = target.files[0];
    if (!file.type.startsWith('image/')) {
      fileError.value = 'Por favor, selecciona un archivo de imagen válido.';
      selectedFile.value = null;
      imagePreview.value = null;
      return;
    }
    if (file.size > 5 * 1024 * 1024) { // 5 MB limit
      fileError.value = 'La imagen es demasiado grande (máx 5MB).';
      selectedFile.value = null;
      imagePreview.value = null;
      return;
    }

    selectedFile.value = file;
    fileError.value = null;
    // Create a URL for image preview
    const reader = new FileReader();
    reader.onload = (e) => {
      imagePreview.value = e.target?.result as string;
    };
    reader.readAsDataURL(file);
    imageUrlInput.value = ''; // Clear URL input if file is selected
  }
};

// Watch for changes in imageUrlInput to update preview if it's a valid URL
watch(imageUrlInput, (newUrl) => {
  if (newUrl && !selectedFile.value) {
    try {
      new URL(newUrl); // Validate URL format
      imagePreview.value = newUrl;
      fileError.value = null;
    } catch (e) {
      imagePreview.value = null;
      fileError.value = 'URL de imagen no válida.';
    }
  } else if (!newUrl && !selectedFile.value) {
    imagePreview.value = null;
    fileError.value = null;
  }
});

const selectImage = () => {
  if (selectedFile.value) {
    emit('imageSelected', { type: 'file', data: selectedFile.value });
    closeModal();
  } else if (imageUrlInput.value) {
    try {
      new URL(imageUrlInput.value); // Final validation
      emit('imageSelected', { type: 'url', data: imageUrlInput.value });
      closeModal();
    } catch (e) {
      fileError.value = 'Por favor, introduce una URL de imagen válida.';
    }
  } else {
    fileError.value = 'Por favor, selecciona una imagen o introduce una URL.';
  }
};

const closeModal = () => {
  emit('update:isOpen', false);
};
</script> 