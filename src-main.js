import { createApp } from 'vue'
import { createPinia } from 'pinia'
import App from './App.vue'
import './assets/main.css'

// Lucide icons
import * as icons from 'lucide-vue-next'

const app = createApp(App)

// Register all Lucide icons globally
for (const [name, component] of Object.entries(icons)) {
  app.component(name, component)
}

app.use(createPinia())
app.mount('#app')
