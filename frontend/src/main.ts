import { createApp } from 'vue'
import App from './App.vue'
import router from './router'
import 'primeicons/primeicons.css'
import vue3GoogleLogin from 'vue3-google-login'
// import vue3GoogleLogin


createApp(App)
  .use(router)
  .use(vue3GoogleLogin, {
    clientId: '283420847611-30s6c97smmltfp62l65aqu0cgkkd1srf.apps.googleusercontent.com'
  })
  .mount('#app')