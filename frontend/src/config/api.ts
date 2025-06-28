// Configuración de la API
export const API_URL = import.meta.env.VITE_API_URL || 'https://nutri-backend.fly.dev';

// Función helper para construir URLs de la API
export const buildApiUrl = (endpoint: string): string => {
  return `${API_URL}${endpoint.startsWith('/') ? endpoint : `/${endpoint}`}`;
};

// Configuración de headers por defecto
export const defaultHeaders = {
  'Content-Type': 'application/json',
};

// Funciones helper para endpoints específicos
export const apiEndpoints = {
  auth: {
    token: () => buildApiUrl('/auth/token'),
    me: () => buildApiUrl('/auth/me'),
  },
  blog: {
    posts: () => buildApiUrl('/blog/posts'),
    post: (id: string | number) => buildApiUrl(`/blog/posts/${id}`),
    categories: () => buildApiUrl('/blog/categories/'),
  },
  alimentos: {
    list: () => buildApiUrl('/alimentos/'),
    bulk: () => buildApiUrl('/alimentos/bulk'),
    byCategory: (categoryId: string | number) => buildApiUrl(`/alimentos/categoria/${categoryId}`),
  },
  categorias: {
    list: () => buildApiUrl('/categorias/'),
  },
  upload: {
    image: () => buildApiUrl('/upload-image/'),
  },
}; 