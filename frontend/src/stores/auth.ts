import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useAuthStore = defineStore('auth', () => {
  const token = ref(localStorage.getItem('token') || '')
  const user = ref(JSON.parse(localStorage.getItem('user') || 'null'))

  const isAuthenticated = computed(() => !!token.value)

  const login = async (username: string, password: string) => {
    try {
      // Credenciales de prueba
      if (username === 'mmujica' && password === 'vitaminas1') {
        const mockToken = 'mock-token-123'
        const mockUser = { username, name: 'María Mujica' }
        
        token.value = mockToken
        user.value = mockUser
        
        localStorage.setItem('token', mockToken)
        localStorage.setItem('user', JSON.stringify(mockUser))
        
        return mockUser
      } else {
        throw new Error('Credenciales inválidas')
      }
    } catch (error) {
      throw error
    }
  }

  const logout = async () => {
    token.value = ''
    user.value = null
    localStorage.removeItem('token')
    localStorage.removeItem('user')
  }

  return {
    token,
    user,
    isAuthenticated,
    login,
    logout
  }
}) 