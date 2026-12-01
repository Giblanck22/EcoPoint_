<script setup>
defineOptions({
  name: 'EcoHeader',
})
import { ref, onMounted, onUnmounted } from 'vue'

import { Recycle, Wallet, UserRound, ChevronDown, Menu, X } from 'lucide-vue-next'

// Recebe o saldo atualizado do App.vue
defineProps({
  saldo: {
    type: Number,
    default: 0,
  },
})

// Controle do menu mobile
const menuAberto = ref(false)

// Controle do link selecionado
const secaoAtiva = ref('#inicio')

// Links de navegação
const links = [
  {
    nome: 'Início',
    destino: '#inicio',
  },
  {
    nome: 'Minha Conta',
    destino: '#dashboard',
  },
  {
    nome: 'Como funciona',
    destino: '#como-funciona',
  },
  {
    nome: 'EcoPoints',
    destino: '#ecopoints',
  },
  {
    nome: 'Recompensas',
    destino: '#recompensas',
  },
  {
    nome: 'Extrato',
    destino: '#extrato',
  },
  {
    nome: 'EcoHubs',
    destino: '#ecohubs',
  },
  {
    nome: 'Meu Impacto',
    destino: '#impacto',
  },
]

// Seleciona uma seção
function selecionarSecao(destino) {
  secaoAtiva.value = destino
  menuAberto.value = false
}

// Atualiza o link ativo quando a URL muda
function atualizarSecao() {
  secaoAtiva.value = window.location.hash || '#inicio'
}

// Formata o saldo de EcoPoints
function formatarSaldo(valor) {
  return Number(valor).toLocaleString('pt-BR')
}

onMounted(() => {
  atualizarSecao()

  window.addEventListener('hashchange', atualizarSecao)
})

onUnmounted(() => {
  window.removeEventListener('hashchange', atualizarSecao)
})
</script>

<template>
  <header class="header">
    <!-- Barra superior -->
    <div class="header-superior">
      <div class="header-container">
        <!-- Logo -->
        <a href="#inicio" class="logo" @click="selecionarSecao('#inicio')">
          <div class="logo-icon">
            <Recycle :size="33" :stroke-width="2.2" />
          </div>

          <span class="logo-texto"> Eco<span>Point</span> </span>
        </a>

        <!-- Área direita -->
        <div class="header-acoes">
          <!-- Saldo de EcoPoints -->
          <a href="#extrato" class="saldo-header" @click="selecionarSecao('#extrato')">
            <Wallet :size="25" />

            <div class="saldo-info">
              <span>Meu saldo</span>

              <strong> {{ formatarSaldo(saldo) }} EcoPoints </strong>
            </div>
          </a>

          <!-- Perfil do usuário -->
          <a href="#dashboard" class="perfil" @click="selecionarSecao('#dashboard')">
            <div class="perfil-icon">
              <UserRound :size="22" />
            </div>

            <div class="perfil-info">
              <span>Olá, reciclador!</span>

              <strong>Minha conta</strong>
            </div>

            <ChevronDown :size="16" class="perfil-seta" />
          </a>

          <!-- Botão menu mobile -->
          <button
            class="menu-mobile"
            type="button"
            :aria-label="menuAberto ? 'Fechar menu' : 'Abrir menu'"
            :aria-expanded="menuAberto"
            aria-controls="menu-navegacao"
            @click="menuAberto = !menuAberto"
          >
            <X v-if="menuAberto" :size="27" />

            <Menu v-else :size="27" />
          </button>
        </div>
      </div>
    </div>

    <!-- Barra de navegação -->
    <nav
      id="menu-navegacao"
      class="navegacao"
      :class="{ aberto: menuAberto }"
      aria-label="Menu principal"
    >
      <div class="nav-container">
        <a
          v-for="link in links"
          :key="link.destino"
          :href="link.destino"
          class="nav-link"
          :class="{
            ativo: secaoAtiva === link.destino,
          }"
          @click="selecionarSecao(link.destino)"
        >
          {{ link.nome }}
        </a>
      </div>
    </nav>
  </header>
</template>

<style scoped>
/* Header principal */

.header {
  width: 100%;
  position: sticky;
  top: 0;
  z-index: 1000;
  background: white;
  box-shadow: 0 3px 15px #123d2b0d;
}

/* Barra superior */

.header-superior {
  background: #123d2b;
  color: white;
}

.header-container {
  max-width: 1280px;
  margin: 0 auto;
  padding: 19px 24px;

  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
}

/* Logo */

.logo {
  display: flex;
  align-items: center;
  gap: 10px;
  text-decoration: none;
  flex-shrink: 0;
}

.logo-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  color: #bce36d;
}

.logo-texto {
  color: white;
  font-size: 30px;
  font-weight: 700;
  letter-spacing: -1.2px;
}

.logo-texto span {
  color: #bce36d;
}

/* Área direita */

.header-acoes {
  display: flex;
  align-items: center;
  gap: 24px;
}

/* Saldo */

.saldo-header {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 16px;

  color: #bce36d;
  background: #ffffff10;
  border: 1px solid #ffffff15;
  border-radius: 10px;

  text-decoration: none;
  transition: 0.2s;
}

.saldo-header:hover {
  background: #ffffff20;
  border-color: #bce36d60;
}

.saldo-info {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.saldo-info span {
  font-size: 11px;
  color: #dce9dd;
}

.saldo-info strong {
  color: #bce36d;
  font-size: 17px;
  font-weight: 700;
  white-space: nowrap;
}

/* Perfil */

.perfil {
  display: flex;
  align-items: center;
  gap: 10px;

  border-left: 1px solid #ffffff25;
  padding-left: 24px;

  color: white;
  text-decoration: none;
}

.perfil-icon {
  width: 42px;
  height: 42px;

  display: flex;
  align-items: center;
  justify-content: center;

  background: #bce36d;
  color: #123d2b;
  border-radius: 50%;

  flex-shrink: 0;
  transition: 0.2s;
}

.perfil:hover .perfil-icon {
  background: #d0ed99;
  transform: scale(1.05);
}

.perfil-info {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.perfil-info span {
  font-size: 11px;
  color: #dce9dd;
}

.perfil-info strong {
  font-size: 13px;
  font-weight: 600;
  white-space: nowrap;
}

.perfil-seta {
  color: #bce36d;
  margin-left: 4px;
}

/* Navegação */

.navegacao {
  background: white;
  border-bottom: 1px solid #e3eedc;
}

.nav-container {
  max-width: 1280px;
  margin: 0 auto;
  padding: 0 24px;

  display: flex;
  align-items: center;
  justify-content: space-between;

  gap: 15px;
}

.nav-link {
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;

  padding: 19px 7px;

  color: #45634d;
  font-size: 13px;
  font-weight: 500;
  text-decoration: none;
  white-space: nowrap;

  transition: 0.2s;
}

.nav-link:hover {
  color: #218653;
}

.nav-link::after {
  content: '';
  position: absolute;

  bottom: 0;
  left: 0;

  width: 100%;
  height: 3px;

  background: #218653;
  border-radius: 3px 3px 0 0;

  transform: scaleX(0);
  transition: transform 0.2s;
}

.nav-link:hover::after,
.nav-link.ativo::after {
  transform: scaleX(1);
}

.nav-link.ativo {
  color: #218653;
  font-weight: 700;
}

/* Menu mobile */

.menu-mobile {
  display: none;
  align-items: center;
  justify-content: center;

  background: transparent;
  border: none;
  color: white;

  cursor: pointer;
}

/* Responsividade */

@media (max-width: 1000px) {
  .header-container {
    padding: 16px 20px;
  }

  .header-acoes {
    gap: 16px;
  }

  .perfil {
    padding-left: 16px;
  }

  .perfil-info {
    display: none;
  }

  .perfil-seta {
    display: none;
  }

  .nav-container {
    gap: 8px;
    padding: 0 15px;
  }

  .nav-link {
    font-size: 12px;
    padding: 18px 5px;
  }
}

@media (max-width: 800px) {
  .menu-mobile {
    display: flex;
  }

  .navegacao {
    display: none;
  }

  .navegacao.aberto {
    display: block;
    max-height: 70vh;
    overflow-y: auto;
  }

  .nav-container {
    flex-direction: column;
    align-items: stretch;
    gap: 0;
    padding: 10px 20px;
  }

  .nav-link {
    justify-content: flex-start;
    padding: 15px 12px;
    border-bottom: 1px solid #edf2e9;
    font-size: 14px;
  }

  .nav-link::after {
    display: none;
  }

  .nav-link.ativo {
    background: #e3eedc;
    border-radius: 6px;
  }
}

@media (max-width: 500px) {
  .header-container {
    padding: 14px 12px;
    gap: 10px;
  }

  .logo {
    gap: 5px;
  }

  .logo-texto {
    font-size: 23px;
  }

  .logo-icon svg {
    width: 26px;
    height: 26px;
  }

  .header-acoes {
    gap: 10px;
  }

  .saldo-header {
    padding: 8px 10px;
    gap: 6px;
  }

  .saldo-header > svg {
    display: none;
  }

  .saldo-info span {
    font-size: 10px;
  }

  .saldo-info strong {
    font-size: 12px;
  }

  .perfil {
    display: none;
  }
}
</style>
