import { defineStore } from 'pinia'

export const useUserStore = defineStore('user', {
  state: () => ({
    users: []
  }),

  actions: {
    async fetchUsers() {
      // Implementar la lógica para obtener usuarios
      this.users = []
    },

    async createUser(userData) {
      // Implementar la lógica para crear usuario
    },

    async updateUser(id, userData) {
      // Implementar la lógica para actualizar usuario
    },

    async deleteUser(id) {
      // Implementar la lógica para eliminar usuario
    }
  }
}) 