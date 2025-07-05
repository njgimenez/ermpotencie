<template>
  <div v-if="isOpen" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50">
    <div class="bg-white rounded-lg shadow-xl max-w-4xl w-full max-h-[90vh] overflow-hidden">
      <!-- Header -->
      <div class="flex items-center justify-between p-6 border-b border-gray-200">
        <h3 class="text-xl font-semibold text-gray-800">Recortar Imagen</h3>
        <button 
          @click="closeModal"
          class="text-gray-400 hover:text-gray-600 transition-colors"
        >
          <svg class="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
          </svg>
        </button>
      </div>

      <!-- Contenido del crop -->
      <div class="p-6">
        <div v-if="!imageSrc" class="mb-4">
          <label class="block text-sm font-medium text-gray-700 mb-2">Subir imagen para recortar</label>
          <input 
            type="file" 
            @change="handleFileUpload" 
            accept="image/*" 
            class="block w-full text-sm text-gray-900 border border-gray-300 rounded-lg cursor-pointer bg-gray-50 focus:outline-none file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-sm file:font-semibold file:bg-blue-50 file:text-blue-700 hover:file:bg-blue-100"
          />
          <p v-if="fileError" class="mt-2 text-sm text-red-600">{{ fileError }}</p>
        </div>

        <!-- Área de crop -->
        <div v-if="imageSrc" class="mb-4">
          <cropper
            ref="cropperRef"
            :src="imageSrc"
            :stencil-props="{}"
            :autoZoom="true"
            :resizeImage="true"
            :imageRestriction="'stencil'"
            class="w-full h-96 border rounded-lg"
            @change="onCropChange"
          />
        </div>

        <!-- Previsualización del resultado -->
        <div v-if="croppedImage" class="mb-4">
          <label class="block text-sm font-medium text-gray-700 mb-2">Resultado del recorte:</label>
          <img :src="croppedImage" alt="Imagen recortada" class="max-w-full h-auto rounded-lg shadow-md border border-gray-200 object-contain max-h-32 mx-auto" />
        </div>
      </div>

      <!-- Footer con botones -->
      <div class="flex justify-end gap-3 p-6 border-t border-gray-200 sticky bottom-0 bg-white z-10">
        <button 
          @click="closeModal"
          class="px-4 py-2 bg-gray-200 text-gray-800 rounded-lg hover:bg-gray-300 transition-colors"
        >
          Cancelar
        </button>
        <button 
          @click="cropImage"
          :disabled="!imageSrc"
          class="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
        >
          Recortar
        </button>
        <button 
          @click="selectCroppedImage"
          :disabled="!croppedImage"
          class="px-4 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
        >
          Usar Imagen Recortada
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, watch, onMounted } from 'vue';
import { Cropper } from 'vue-advanced-cropper';
import 'vue-advanced-cropper/dist/style.css';

const props = defineProps({
  isOpen: {
    type: Boolean,
    default: false,
  },
  initialImage: {
    type: String,
    default: '',
  },
});

const emit = defineEmits(['update:isOpen', 'imageCropped']);

const cropperRef = ref();
const imageSrc = ref<string>('');
const croppedImage = ref<string>('');
const fileError = ref<string>('');
const cropResult = ref<any>(null);

watch(() => props.isOpen, (newVal) => {
  if (!newVal) {
    imageSrc.value = '';
    croppedImage.value = '';
    fileError.value = '';
    cropResult.value = null;
  } else if (props.initialImage) {
    imageSrc.value = props.initialImage;
    croppedImage.value = '';
    fileError.value = '';
    cropResult.value = null;
  }
});

onMounted(() => {
  if (props.isOpen && props.initialImage) {
    imageSrc.value = props.initialImage;
  }
});

const handleFileUpload = (event: Event) => {
  const target = event.target as HTMLInputElement;
  if (target.files && target.files[0]) {
    const file = target.files[0];
    if (!file.type.startsWith('image/')) {
      fileError.value = 'Por favor, selecciona un archivo de imagen válido.';
      return;
    }
    if (file.size > 10 * 1024 * 1024) {
      fileError.value = 'La imagen es demasiado grande (máx 10MB).';
      return;
    }
    fileError.value = '';
    const reader = new FileReader();
    reader.onload = (e) => {
      imageSrc.value = e.target?.result as string;
      croppedImage.value = '';
      cropResult.value = null;
    };
    reader.readAsDataURL(file);
  }
};

const onCropChange = (result: any) => {
  cropResult.value = result;
};

const cropImage = () => {
  if (cropperRef.value && cropResult.value) {
    const canvas = cropperRef.value.getResult().canvas;
    if (canvas) {
      croppedImage.value = canvas.toDataURL('image/png');
    }
  }
};

const selectCroppedImage = () => {
  if (croppedImage.value) {
    // Convertir base64 a File
    const base64Data = croppedImage.value.split(',')[1];
    const byteCharacters = atob(base64Data);
    const byteNumbers = new Array(byteCharacters.length);
    for (let i = 0; i < byteCharacters.length; i++) {
      byteNumbers[i] = byteCharacters.charCodeAt(i);
    }
    const byteArray = new Uint8Array(byteNumbers);
    const file = new File([byteArray], 'cropped-image.png', { type: 'image/png' });
    emit('imageCropped', { type: 'file', data: file });
    closeModal();
  }
};

const closeModal = () => {
  emit('update:isOpen', false);
};
</script>

<style scoped>
/* Estilos adicionales para el cropper si es necesario */
</style> 