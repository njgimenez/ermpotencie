import { defineStore } from 'pinia'
import axios from 'axios'

interface User {
  id: number;
  username: string;
  role: string; // 'admin' | 'paciente' | 'staff'
  is_first_login: boolean;
  created_at: string;
  expires_at: string | null;
  is_active: boolean;
}

interface Token {
  access_token: string;
  token_type: string;
}

export const useUserStore = defineStore('user', {
  state: () => ({
    users: [] as User[],
    currentUser: null as User | null,
    token: localStorage.getItem('token') || null,
    isAuthenticated: !!localStorage.getItem('token'),
  }),

  actions: {
    async login(username: string, password: string) {
      try {
        console.log('UserStore: Iniciando login para', username)
        const formData = new FormData()
        formData.append('username', username)
        formData.append('password', password)

        const response = await axios.post<Token>('https://backend-nameless-pine-2780.fly.dev/auth/token', formData)
        this.token = response.data.access_token
        localStorage.setItem('token', this.token)
        this.isAuthenticated = true
        console.log('UserStore: Token obtenido y isAuthenticated =', this.isAuthenticated)
        
        // Configurar el token en axios para futuras peticiones
        axios.defaults.headers.common['Authorization'] = `Bearer ${this.token}`
        
        // Obtener la información del usuario después del login
        await this.fetchCurrentUser()
        console.log('UserStore: fetchCurrentUser completado en login. currentUser =', this.currentUser)
        
        return true
      } catch (error) {
        console.error('UserStore: Error en login:', error)
        throw error
      }
    },

    logout() {
      console.log('UserStore: Ejecutando logout')
      this.token = null
      this.currentUser = null
      this.isAuthenticated = false
      localStorage.removeItem('token')
      delete axios.defaults.headers.common['Authorization']
      console.log('UserStore: Logout completado. isAuthenticated =', this.isAuthenticated)
    },

    async fetchCurrentUser() {
      console.log('UserStore: Iniciando fetchCurrentUser. Token actual:', this.token)
      if (!this.token) {
        this.currentUser = null
        this.isAuthenticated = false
        console.log('UserStore: No hay token, estableciendo currentUser a null.')
        return
      }
      try {
        axios.defaults.headers.common['Authorization'] = `Bearer ${this.token}`
        const response = await axios.get<User>('https://backend-nameless-pine-2780.fly.dev/users/me')
        this.currentUser = response.data
        this.isAuthenticated = true
        console.log('UserStore: Usuario actual obtenido. currentUser =', this.currentUser, 'isAuthenticated =', this.isAuthenticated)
      } catch (error) {
        console.error('UserStore: Error al obtener el usuario actual:', error)
        this.logout() // Cerrar sesión si el token es inválido o expirado
        throw error
      }
    },

    async fetchUsers() {
      try {
        const response = await axios.get<User[]>('https://backend-nameless-pine-2780.fly.dev/users/')
        this.users = response.data
      } catch (error) {
        console.error('UserStore: Error al obtener usuarios:', error)
        throw error
      }
    },

    async createUser(userData: Omit<User, 'id' | 'created_at' | 'is_first_login'> & { password: string }) {
      try {
        const response = await axios.post<User>('https://backend-nameless-pine-2780.fly.dev/users/', userData)
        this.users.push(response.data)
        return response.data
      } catch (error) {
        console.error('UserStore: Error al crear usuario:', error)
        throw error
      }
    },

    async updateUser(id: number, userData: Partial<User>) {
      try {
        const response = await axios.put<User>(`https://backend-nameless-pine-2780.fly.dev/users/${id}`, userData)
        const index = this.users.findIndex(user => user.id === id)
        if (index !== -1) {
          this.users[index] = response.data
        }
        return response.data
      } catch (error) {
        console.error('UserStore: Error al actualizar usuario:', error)
        throw error
      }
    },

    async deleteUser(id: number) {
      try {
        await axios.delete(`https://backend-nameless-pine-2780.fly.dev/users/${id}`)
        this.users = this.users.filter(user => user.id !== id)
      } catch (error) {
        console.error('UserStore: Error al eliminar usuario:', error)
        throw error
      }
    },

    async changePassword(passwordData: { current_password?: string; new_password: string }) {
      try {
        await axios.post('https://backend-nameless-pine-2780.fly.dev/users/change-password', passwordData)
        await this.fetchCurrentUser()
      } catch (error) {
        console.error('UserStore: Error al cambiar contraseña:', error)
        throw error
      }
    }
  }
}) 