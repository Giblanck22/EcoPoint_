

import {
  createRouter,
  createWebHistory
} from 'vue-router'

import {
  estaAutenticado
} from '../services/auth.js'

import LoginView from '../views/LoginView.vue'
import CadastroView from '../views/CadastroView.vue'
import HomeView from '../views/HomeView.vue'

const routes = [
  {
    path: '/',
    redirect: '/inicio'
  },
  {
    path: '/login',
    name: 'login',
    component: LoginView,
    meta: {
      somenteVisitante: true
    }
  },
  {
    path: '/cadastro',
    name: 'cadastro',
    component: CadastroView,
    meta: {
      somenteVisitante: true
    }
  },
  {
    path: '/inicio',
    name: 'inicio',
    component: HomeView,
    meta: {
      requerAuth: true
    }
  },

  // ÁREA DA COOPERATIVA
  {
    path: '/cooperativa',
    name: 'CooperativaLogin',
    component: () => import('../views/CooperativaLoginView.vue')
  },
  {
    path: '/cooperativa/dashboard',
    name: 'CooperativaDashboard',
    component: () => import('../views/CooperativaDashboardView.vue'),
    meta: {
      requiresCooperativa: true
    }
  },

  {
    path: '/:pathMatch(.*)*',
    redirect: '/'
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes,

  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) {
      return savedPosition
    }

    if (to.hash) {
      return {
        el: to.hash,
        behavior: 'smooth',
        top: 165
      }
    }

    return { top: 0 }
  }
})

// Proteção de rotas
router.beforeEach(to => {
  const autenticado = estaAutenticado()

  if (to.meta.requerAuth && !autenticado) {
    return { name: 'login' }
  }

  if (to.meta.somenteVisitante && autenticado) {
    return { name: 'inicio' }
  }

  // Proteção da área da cooperativa
  if (to.meta.requiresCooperativa) {
    const cooperativaAutenticada =
      localStorage.getItem('ecopoint_cooperativa') === 'true'

    if (!cooperativaAutenticada) {
      return { name: 'CooperativaLogin' }
    }
  }
})

export default router
