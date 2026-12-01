
<script setup>
import { ref, computed } from 'vue'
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
  movimentacoesIniciais
} from '../data/extrato.js'

import {
  usuarioAtual,
  logout
} from '../services/auth.js'

const router = useRouter()

const nomeUsuario = computed(() => {
  return usuarioAtual.value?.nome
    ?.split(' ')[0] || 'reciclador'
})

// A conta demo recebe o histórico demonstrativo.
// Novos usuários começam sem movimentações.

const movimentacoes = ref(
  usuarioAtual.value?.id === 'demo'
    ? movimentacoesIniciais.map(item => ({ ...item }))
    : []
)

// Calcula o saldo
const saldo = computed(() => {
  return movimentacoes.value.reduce(
    (total, item) => total + Number(item.pontos),
    0
  )
})

// Resgate de recompensas
function realizarResgate(recompensa) {
  const custo = Number(recompensa.pontos)

  if (!Number.isFinite(custo) || custo <= 0) {
    alert('Recompensa inválida.')
    return
  }

  if (saldo.value < custo) {
    alert('Saldo insuficiente.')
    return
  }

  movimentacoes.value.unshift({
    id: crypto.randomUUID(),

    tipo: 'saida',

    titulo: 'Resgate de recompensa',

    descricao: `Vale de R$ ${recompensa.valor},00`,

    data: new Date().toLocaleDateString('pt-BR'),

    pontos: -custo
  })

  alert('Recompensa resgatada com sucesso!')
}

// Encerra a sessão
function sairDaConta() {
  logout()
  router.replace('/login')
}
</script>

<template>

  <Header
    :saldo="saldo"
    :nome-usuario="nomeUsuario"
    @sair="sairDaConta"
  />

  <main
    id="inicio"
    class="conteudo"
  >

    <Banner />

    <Dashboard
      :saldo="saldo"
      :movimentacoes="movimentacoes"
      :nome-usuario="nomeUsuario"
    />

    <ComoFunciona />

    <EcoPoints />

    <Recompensas
      :saldo="saldo"
      @resgatar="realizarResgate"
    />

    <Extrato
      :saldo="saldo"
      :movimentacoes="movimentacoes"
    />

    <EcoHubs />

    <ImpactoAmbiental
      :movimentacoes="movimentacoes"
    />

  </main>

</template>
