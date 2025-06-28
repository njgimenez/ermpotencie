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