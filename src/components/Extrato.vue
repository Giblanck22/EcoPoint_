
<script setup>
import { ref, computed } from 'vue'

import {
  Wallet,
  ArrowDownLeft,
  ArrowUpRight,
  Ticket,
  History
} from 'lucide-vue-next'

const props = defineProps({
  saldo: {
    type: Number,
    required: true
  },

  movimentacoes: {
    type: Array,
    required: true
  }
})

// Filtro selecionado
const filtro = ref('todas')

// Total de pontos recebidos
const totalRecebido = computed(() => {
  return props.movimentacoes
    .filter(item => item.tipo === 'entrada')
    .reduce((total, item) => total + item.pontos, 0)
})

// Total de pontos utilizados
const totalResgatado = computed(() => {
  return Math.abs(
    props.movimentacoes
      .filter(item => item.tipo === 'resgate')
      .reduce((total, item) => total + item.pontos, 0)
  )
})

// Filtra as movimentações
const movimentacoesFiltradas = computed(() => {
  if (filtro.value === 'todas') {
    return props.movimentacoes
  }

  return props.movimentacoes.filter(
    item => item.tipo === filtro.value
  )
})

function formatarPontos(valor) {
  return valor.toLocaleString('pt-BR')
}
</script>

<template>
  <section id="extrato" class="extrato">

    <div class="secao-titulo">

      <span>ACOMPANHE SUAS MOVIMENTAÇÕES</span>

      <h2>Meu extrato</h2>

      <p>
        Acompanhe seus ganhos, resgates
        e histórico de reciclagem.
      </p>

    </div>

    <!-- Cards de resumo -->

    <div class="resumo-grid">

      <article class="resumo-card saldo-card">

        <Wallet :size="30" />

        <p>Saldo disponível</p>

        <strong>{{ formatarPontos(saldo) }}</strong>

        <small>EcoPoints</small>

      </article>

      <article class="resumo-card">

        <ArrowDownLeft :size="30" />

        <p>Total recebido</p>

        <strong>
          {{ formatarPontos(totalRecebido) }}
        </strong>

        <small>EcoPoints</small>

      </article>

      <article class="resumo-card">

        <ArrowUpRight :size="30" />

        <p>Total resgatado</p>

        <strong>
          {{ formatarPontos(totalResgatado) }}
        </strong>

        <small>EcoPoints</small>

      </article>

    </div>

    <!-- Histórico de movimentações -->

    <div class="historico">

      <div class="historico-topo">

        <div class="historico-titulo">

          <History :size="25" />

          <h3>Histórico de movimentações</h3>

        </div>

        <div class="filtros">

          <button
            :class="{ ativo: filtro === 'todas' }"
            @click="filtro = 'todas'"
          >
            Todas
          </button>

          <button
            :class="{ ativo: filtro === 'entrada' }"
            @click="filtro = 'entrada'"
          >
            Entradas
          </button>

          <button
            :class="{ ativo: filtro === 'resgate' }"
            @click="filtro = 'resgate'"
          >
            Resgates
          </button>

        </div>

      </div>

      <div class="movimentacoes">

        <article
          v-for="item in movimentacoesFiltradas"
          :key="item.id"
          class="movimentacao"
        >

          <div
            class="movimentacao-icone"
            :class="item.tipo"
          >
            <ArrowDownLeft
              v-if="item.tipo === 'entrada'"
              :size="25"
            />

            <Ticket
              v-else
              :size="25"
            />
          </div>

          <div class="movimentacao-info">

            <h4>{{ item.titulo }}</h4>

            <p>{{ item.descricao }}</p>

            <small>{{ item.data }}</small>

          </div>

          <strong
            class="movimentacao-pontos"
            :class="item.tipo"
          >
            {{ item.pontos > 0 ? '+' : '' }}
            {{ formatarPontos(item.pontos) }} pts
          </strong>

        </article>

        <div
          v-if="movimentacoesFiltradas.length === 0"
          class="vazio"
        >
          Nenhuma movimentação encontrada.
        </div>

      </div>

    </div>

  </section>
</template>

<style scoped>
.extrato {
  margin-top: 56px;
  scroll-margin-top: 30px;
}

.secao-titulo {
  margin-bottom: 28px;
}

.secao-titulo span {
  color: var(--verde-principal);
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 1px;
}

.secao-titulo h2 {
  color: var(--verde-floresta);
  font-size: 30px;
  margin: 10px 0;
}

.secao-titulo p {
  color: #627267;
  font-size: 15px;
}

/* Cards de resumo */

.resumo-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
  margin-bottom: 28px;
}

.resumo-card {
  background: white;
  border: 1px solid #dfe8db;
  border-radius: 16px;
  padding: 28px;
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 12px;
  color: var(--verde-principal);
}

.resumo-card p {
  color: #627267;
  font-size: 14px;
}

.resumo-card strong {
  color: var(--verde-floresta);
  font-size: 36px;
}

.resumo-card small {
  color: #627267;
  font-size: 13px;
}

.saldo-card {
  background: var(--verde-floresta);
  color: var(--verde-lima);
}

.saldo-card strong {
  color: var(--verde-lima);
}

.saldo-card p,
.saldo-card small {
  color: white;
}

/* Histórico */

.historico {
  background: white;
  border: 1px solid #dfe8db;
  border-radius: 16px;
  padding: 28px;
}

.historico-topo {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 20px;
  flex-wrap: wrap;
  margin-bottom: 24px;
}

.historico-titulo {
  display: flex;
  align-items: center;
  gap: 12px;
  color: var(--verde-principal);
}

.historico-titulo h3 {
  font-size: 21px;
  color: var(--verde-floresta);
}

/* Filtros */

.filtros {
  display: flex;
  gap: 6px;
  background: #f3f7f0;
  padding: 5px;
  border-radius: 8px;
}

.filtros button {
  background: transparent;
  border: none;
  padding: 10px 16px;
  border-radius: 6px;
  color: #627267;
  font-weight: 600;
  cursor: pointer;
  transition: 0.2s;
}

.filtros button.ativo {
  background: var(--verde-floresta);
  color: white;
}

/* Movimentações */

.movimentacao {
  display: flex;
  align-items: center;
  gap: 18px;
  padding: 20px 0;
  border-bottom: 1px solid #e5ede1;
}

.movimentacao:last-child {
  border-bottom: none;
}

.movimentacao-icone {
  padding: 15px;
  border-radius: 12px;
  display: flex;
}

.movimentacao-icone.entrada {
  background: #e5f0dd;
  color: #238b57;
}

.movimentacao-icone.resgate {
  background: #f8eee5;
  color: #b66d32;
}

.movimentacao-info {
  flex: 1;
}

.movimentacao-info h4 {
  color: var(--verde-floresta);
  font-size: 16px;
  margin-bottom: 6px;
}

.movimentacao-info p {
  color: #627267;
  font-size: 13px;
  margin-bottom: 6px;
}

.movimentacao-info small {
  color: #627267;
  font-size: 12px;
}

.movimentacao-pontos {
  font-size: 19px;
  white-space: nowrap;
}

.movimentacao-pontos.entrada {
  color: #238b57;
}

.movimentacao-pontos.resgate {
  color: #b66d32;
}

.vazio {
  padding: 40px;
  text-align: center;
  color: #627267;
}

/* Responsividade */

@media (max-width: 700px) {
  .resumo-grid {
    grid-template-columns: 1fr;
  }

  .historico {
    padding: 18px;
  }

  .movimentacao {
    gap: 12px;
  }

  .movimentacao-pontos {
    font-size: 14px;
  }

  .movimentacao-info h4 {
    font-size: 14px;
  }
}
</style>
