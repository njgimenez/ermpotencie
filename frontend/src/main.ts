import { createApp } from 'vue'
import { createPinia } from 'pinia'
import App from './App.vue'
import router from './router'
import './assets/main.css'
// import { useUserStore } from './stores/userStore' // Ya no es necesario aquí

console.log('Main.ts: Objeto router importado:', router);

const app = createApp(App)
const pinia = createPinia()

app.use(pinia)
app.use(router)

// La carga inicial del usuario se manejará en router.beforeEach
app.mount('#app')
