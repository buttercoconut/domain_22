import { createApp } from 'vue'
import App from './App.vue'
import axios from 'axios'

axios.defaults.baseURL = '' // adjust if needed

createApp(App).mount('#app')
