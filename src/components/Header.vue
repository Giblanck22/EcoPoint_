<script setup>
import { ref, onMounted, onUnmounted } from 'vue'

import {
  Recycle,
  Wallet,
  UserRound,
  ChevronDown,
  Menu,
  X,
  LogOut,
} from 'lucide-vue-next'

defineOptions({
  name: 'EcoHeader',
})

// Propriedades recebidas do HomeView
defineProps({
  saldo: {
    type: Number,
    default: 0,
  },
  nomeUsuario: {
    type: String,
    default: 'reciclador',
  },
})

// Eventos
const emit = defineEmits(['sair'])

// Controle dos menus
const menuAberto = ref(false)
const perfilAberto = ref(false)
const perfilWrapper = ref(null)

// Controle da seção selecionada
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
  perfilAberto.value = false
}

// Atualiza a seção ativa
function atualizarSecao() {
  secaoAtiva.value = window.location.hash || '#inicio'
}

// Formata o saldo
function formatarSaldo(valor) {
  return Number(valor).toLocaleString('pt-BR')
}

// Abre ou fecha o menu do perfil
function alternarPerfil() {
  perfilAberto.value = !perfilAberto.value
  menuAberto.value = false
}

// Abre ou fecha o menu mobile
function alternarMenu() {
  menuAberto.value = !menuAberto.value
  perfilAberto.value = false
}

// Encerra a sessão
function sairDaConta() {
  perfilAberto.value = false
  menuAberto.value = false

  emit('sair')
}

// Fecha o perfil ao clicar fora
function fecharAoClicarFora(evento) {
  if (
    perfilWrapper.value &&
    !perfilWrapper.value.contains(evento.target)
  ) {
    perfilAberto.value = false
  }
}

// Fecha os menus ao pressionar ESC
function fecharComEscape(evento) {
  if (evento.key === 'Escape') {
    perfilAberto.value = false
    menuAberto.value = false
  }
}

onMounted(() => {
  atualizarSecao()

  window.addEventListener('hashchange', atualizarSecao)

  document.addEventListener('click', fecharAoClicarFora)

  document.addEventListener('keydown', fecharComEscape)
})

onUnmounted(() => {
  window.removeEventListener('hashchange', atualizarSecao)

  document.removeEventListener('click', fecharAoClicarFora)

  document.removeEventListener('keydown', fecharComEscape)
})
</script>

<template>
  <header class="header">
    <!-- Barra superior -->
    <div class="header-superior">
      <div class="header-container">
        <!-- Logo -->
        <a
          href="#inicio"
          class="logo"
          @click="selecionarSecao('#inicio')"
        >
          <div class="logo-icon">
            <Recycle :size="33" :stroke-width="2.2" />
          </div>

          <span class="logo-texto">
            Eco<span>Point</span>
          </span>
        </a>

        <!-- Área direita -->
        <div class="header-acoes">
          <!-- Saldo de EcoPoints -->
          <a
            href="#extrato"
            class="saldo-header"
            @click="selecionarSecao('#extrato')"
          >
            <Wallet :size="25" />

            <div class="saldo-info">
              <span>Meu saldo</span>

              <strong>
                {{ formatarSaldo(saldo) }} EcoPoints
              </strong>
            </div>
          </a>

          <!-- Perfil do usuário -->
          <div
            ref="perfilWrapper"
            class="perfil-wrapper"
          >
            <button
              type="button"
              class="perfil"
              aria-label="Menu da minha conta"
              :aria-expanded="perfilAberto"
              aria-controls="menu-perfil"
              @click="alternarPerfil"
            >
              <div class="perfil-icon">
                <UserRound :size="22" />
              </div>

              <div class="perfil-info">
                <span>Olá, {{ nomeUsuario }}!</span>

                <strong>Minha conta</strong>
              </div>

              <ChevronDown
                :size="16"
                class="perfil-seta"
                :class="{ girada: perfilAberto }"
              />
            </button>

            <!-- Menu suspenso -->
            <Transition name="dropdown">
              <div
                v-if="perfilAberto"
                id="menu-perfil"
                class="perfil-dropdown"
              >
                <!-- Identificação do usuário -->
                <div class="dropdown-usuario">
                  <div class="dropdown-avatar">
                    <UserRound :size="22" />
                  </div>

                  <div class="dropdown-info">
                    <strong>{{ nomeUsuario }}</strong>
                    <span>Reciclador EcoPoint</span>
                  </div>
                </div>

                <div class="dropdown-divisor"></div>

                <!-- Minha conta -->
                <a
                  href="#dashboard"
                  class="dropdown-item"
                  @click="selecionarSecao('#dashboard')"
                >
                  <UserRound :size="18" />

                  Minha conta
                </a>

                <!-- Meu saldo -->
                <a
                  href="#extrato"
                  class="dropdown-item"
                  @click="selecionarSecao('#extrato')"
                >
                  <Wallet :size="18" />

                  Meu extrato
                </a>

                <div class="dropdown-divisor"></div>

                <!-- Sair da conta -->
                <button
                  type="button"
                  class="dropdown-item sair"
                  @click="sairDaConta"
                >
                  <LogOut :size="18" />

                  Sair da conta
                </button>
              </div>
            </Transition>
          </div>

          <!-- Botão menu mobile -->
          <button
            class="menu-mobile"
            type="button"
            :aria-label="
              menuAberto ? 'Fechar menu' : 'Abrir menu'
            "
            :aria-expanded="menuAberto"
            aria-controls="menu-navegacao"
            @click="alternarMenu"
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

        <!-- Logout adicional no menu mobile -->
        <button
          type="button"
          class="logout-mobile"
          @click="sairDaConta"
        >
          <LogOut :size="18" />

          Sair da conta
        </button>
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

.perfil-wrapper {
  position: relative;
}

.perfil {
  display: flex;
  align-items: center;
  gap: 10px;

  background: transparent;
  border: none;
  border-left: 1px solid #ffffff25;
  padding: 0 0 0 24px;

  color: white;
  text-decoration: none;
  text-align: left;
  font-family: inherit;
  cursor: pointer;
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
  transition: transform 0.2s;
}

.perfil-seta.girada {
  transform: rotate(180deg);
}

/* Menu suspenso do perfil */

.perfil-dropdown {
  position: absolute;
  top: calc(100% + 16px);
  right: 0;

  width: 235px;
  padding: 8px;

  background: white;
  border: 1px solid #e3eedc;
  border-radius: 12px;

  box-shadow: 0 8px 30px #00000020;
  z-index: 1100;
}

/* Identificação do usuário */

.dropdown-usuario {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 10px;
}

.dropdown-avatar {
  width: 42px;
  height: 42px;

  display: flex;
  align-items: center;
  justify-content: center;

  background: #e3eedc;
  color: #218653;
  border-radius: 50%;
  flex-shrink: 0;
}

.dropdown-info {
  display: flex;
  flex-direction: column;
  gap: 4px;
  min-width: 0;
}

.dropdown-info strong {
  font-size: 14px;
  font-weight: 700;
  color: #123d2b;
  overflow-wrap: anywhere;
}

.dropdown-info span {
  font-size: 11px;
  color: #75867a;
}

/* Divisores */

.dropdown-divisor {
  height: 1px;
  background: #edf2e9;
  margin: 5px 0;
}

/* Opções do perfil */

.dropdown-item {
  display: flex;
  align-items: center;
  gap: 10px;

  width: 100%;
  padding: 12px;

  background: transparent;
  border: none;
  border-radius: 7px;
  box-sizing: border-box;

  color: #123d2b;
  font-size: 13px;
  font-weight: 500;
  font-family: inherit;
  text-align: left;
  text-decoration: none;

  cursor: pointer;
  transition: 0.2s;
}

.dropdown-item:hover {
  background: #edf5e7;
  color: #218653;
}

/* Botão sair */

.dropdown-item.sair {
  color: #dc2626;
}

.dropdown-item.sair:hover {
  background: #fef2f2;
  color: #b91c1c;
}

/* Animação do menu suspenso */

.dropdown-enter-active,
.dropdown-leave-active {
  transition:
    opacity 0.2s ease,
    transform 0.2s ease;
}

.dropdown-enter-from,
.dropdown-leave-to {
  opacity: 0;
  transform: translateY(-8px);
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

.logout-mobile {
  display: none;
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

  .logout-mobile {
    display: flex;
    align-items: center;
    gap: 10px;

    padding: 15px 12px;
    margin-top: 8px;

    background: #fef2f2;
    color: #dc2626;

    border: none;
    border-radius: 6px;

    font-size: 14px;
    font-family: inherit;
    cursor: pointer;
  }

  .logout-mobile:hover {
    background: #fee2e2;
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
    gap: 8px;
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
    padding-left: 0;
    border-left: none;
  }

  .perfil-icon {
    width: 32px;
    height: 32px;
  }

  .perfil-icon svg {
    width: 18px;
    height: 18px;
  }

  .perfil-dropdown {
    width: 220px;
    right: -35px;
  }
}

@media (max-width: 380px) {
  .perfil-wrapper {
    display: none;
  }

  .logo-texto {
    font-size: 21px;
  }

  .header-acoes {
    gap: 6px;
  }
}
</style>
