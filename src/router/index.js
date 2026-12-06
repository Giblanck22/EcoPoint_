import { createRouter, createWebHistory } from 'vue-router'
import { estaAutenticado, estaAutenticadoComoCooperativa } from '../services/auth.js'
import LoginView from '../views/LoginView.vue'
import CadastroView from '../views/CadastroView.vue'
import HomeView from '../views/HomeView.vue'
const routes = [
  { path: '/', redirect: '/inicio' },
  { path: '/login', name: 'login', component: LoginView, meta: { somenteVisitante: true } },
  { path: '/cadastro', name: 'cadastro', component: CadastroView, meta: { somenteVisitante: true } },
  { path: '/inicio', name: 'inicio', component: HomeView, meta: { requerAuth: true } },
  { path: '/cooperativa', name: 'CooperativaLogin', component: () => import('../views/CooperativaLoginView.vue') },
  { path: '/cooperativa/dashboard', name: 'CooperativaDashboard', component: () => import('../views/CooperativaDashboardView.vue'), meta: { requiresCooperativa: true } },
  { path: '/:pathMatch(.*)*', redirect: '/' }
]
const router = createRouter({
  history: createWebHistory(), routes,
  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) return savedPosition
    if (to.hash) return { el: to.hash, behavior: 'smooth', top: 165 }
    return { top: 0 }
  }
})
router.beforeEach(to => {
  const autenticado = estaAutenticado()
  const cooperativa = estaAutenticadoComoCooperativa()
  if (to.meta.requiresCooperativa && !cooperativa) return { name: 'CooperativaLogin' }
  if (to.name === 'CooperativaLogin' && cooperativa) return { name: 'CooperativaDashboard' }
  if (to.meta.requerAuth && !autenticado) return { name: 'login' }
  if (to.meta.requerAuth && cooperativa) return { name: 'CooperativaDashboard' }
  if (to.meta.somenteVisitante && autenticado) return { name: cooperativa ? 'CooperativaDashboard' : 'inicio' }
})
export default router
