<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'

import Header from '../components/Header.vue'
import Banner from '../components/Banner.vue'
import Dashboard from '../components/Dashboard.vue'
import ComoFunciona from '../components/ComoFunciona.vue'
import EcoPoints from '../components/EcoPoints.vue'
import Recompensas from '../components/Recompensas.vue'
import Extrato from '../components/Extrato.vue'
import EcoHubs from '../components/EcoHubs.vue'
import ImpactoAmbiental from '../components/ImpactoAmbiental.vue'

import {
  usuarioAtual,
  logout,
} from '../services/auth.js'

import {
  buscarDadosUsuario,
  resgatarRecompensa,
} from '../services/usuario.js'

const router = useRouter()

// Estados da aplicação
const saldo = ref(0)
const movimentacoes = ref([])
const carregando = ref(true)
const resgatando = ref(false)
const erro = ref('')
const sucesso = ref('')

// Nome do usuário autenticado
const nomeUsuario = computed(() => {
  return usuarioAtual.value?.nome
    ?.trim()
    .split(' ')[0] || 'reciclador'
})

// Carrega saldo e movimentações reais
async function carregarDados() {
  carregando.value = true
  erro.value = ''

  try {
    const dados = await buscarDadosUsuario()

    saldo.value = dados.saldo
    movimentacoes.value = dados.movimentacoes
  } catch (error) {
    erro.value = error.message
  } finally {
    carregando.value = false
  }
}

// Realiza o resgate no back-end
async function realizarResgate(recompensa) {
  if (resgatando.value || carregando.value) return

  erro.value = ''
  sucesso.value = ''

  if (saldo.value < recompensa.pontos) {
    erro.value = 'Saldo insuficiente.'
    return
  }

  resgatando.value = true

  try {
    const resultado = await resgatarRecompensa(
      recompensa.id
    )

    // Atualiza o saldo retornado pelo servidor
    saldo.value = resultado.saldo

    // Adiciona a movimentação registrada no banco
    movimentacoes.value.unshift(
      resultado.movimentacao
    )

    sucesso.value = 'Recompensa resgatada com sucesso!'

    window.alert(sucesso.value)
  } catch (error) {
    erro.value = error.message

    window.alert(erro.value)
  } finally {
    resgatando.value = false
  }
}

// Encerra a sessão
function sairDaConta() {
  logout()

  router.replace('/login')
}

// Carrega os dados ao entrar na página
onMounted(() => {
  carregarDados()
})
</script>

<template>
  <Header
    :saldo="saldo"
    :nome-usuario="nomeUsuario"
    @sair="sairDaConta"
  />

  <main id="inicio">

    <Banner />

    <div class="conteudo-principal">

      <!-- Carregamento -->
      <div
        v-if="carregando"
        class="status-carregando"
      >
        <div class="spinner"></div>

        Carregando informações da sua conta...
      </div>

      <!-- Mensagem de erro -->
      <div
        v-if="erro"
        class="status-erro"
        role="alert"
      >
        <span>{{ erro }}</span>

        <button
          type="button"
          @click="carregarDados"
        >
          Tentar novamente
        </button>
      </div>

      <!-- Mensagem de sucesso -->
      <div
        v-if="sucesso"
        class="status-sucesso"
        role="status"
      >
        {{ sucesso }}

        <button
          type="button"
          @click="sucesso = ''"
        >
          Fechar
        </button>
      </div>

      <!-- Dashboard -->
      <Dashboard
        :saldo="saldo"
        :movimentacoes="movimentacoes"
        :nome-usuario="nomeUsuario"
      />

      <!-- Como funciona -->
      <ComoFunciona />

      <!-- Materiais e simulador -->
      <EcoPoints />

      <!-- Recompensas -->
      <Recompensas
        :saldo="saldo"
        @resgatar="realizarResgate"
      />

      <!-- Extrato -->
      <Extrato
        :saldo="saldo"
        :movimentacoes="movimentacoes"
      />

      <!-- Pontos de coleta -->
      <EcoHubs />

      <!-- Impacto ambiental -->
      <ImpactoAmbiental
        :movimentacoes="movimentacoes"
      />

    </div>

  </main>
</template>

<style scoped>
.conteudo-principal {
  max-width: 1280px;
  margin: 0 auto;
  padding: 24px 24px 60px;
}

/* Carregamento */

.status-carregando {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
  padding: 20px;
  margin-bottom: 20px;
  border-radius: 10px;
  background: #e3eedc;
  color: #123d2b;
  font-size: 14px;
}

.spinner {
  width: 20px;
  height: 20px;
  border: 3px solid #c5dac0;
  border-top-color: #218653;
  border-radius: 50%;
  animation: girar 0.8s linear infinite;
}

@keyframes girar {
  to {
    transform: rotate(360deg);
  }
}

/* Mensagens */

.status-erro,
.status-sucesso {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 12px;
  padding: 16px 20px;
  border-radius: 10px;
  margin-bottom: 20px;
  font-size: 14px;
}

.status-erro {
  background: #fef2f2;
  color: #b91c1c;
  border: 1px solid #fecaca;
}

.status-sucesso {
  background: #e3eedc;
  color: #166534;
  border: 1px solid #c5dac0;
}

.status-erro button,
.status-sucesso button {
  border: none;
  background: transparent;
  color: inherit;
  font-weight: 700;
  cursor: pointer;
  text-decoration: underline;
}

/* Responsividade */

@media (max-width: 700px) {
  .conteudo-principal {
    padding: 15px 15px 40px;
  }
}
</style>
