<script setup>
import { ref, onMounted } from 'vue'

import {
  Ticket,
  Store,
  Gift,
  Info
} from 'lucide-vue-next'

import {
  recompensas,
  carregarRecompensas
} from '../data/recompensas.js'

defineOptions({
  name: 'EcoRecompensas'
})
// Recebe o saldo do componente principal
const props = defineProps({
  saldo: {
    type: Number,
    required: true
  },

  resgatando: {
    type: Boolean,
    default: false
  }
})

// Envia o evento de resgate ao HomeView
const emit = defineEmits(['resgatar'])

// Estados do componente
const carregando = ref(true)
const erro = ref('')

// Formata valores monetários
function formatarValor(valor) {
  return Number(valor).toLocaleString(
    'pt-BR',
    {
      style: 'currency',
      currency: 'BRL'
    }
  )
}

// Carrega as recompensas do banco
async function carregarDados() {
  carregando.value = true
  erro.value = ''

  try {
    await carregarRecompensas()
  } catch (error) {
    erro.value = error.message

    console.error(
      'Erro ao carregar recompensas:',
      error
    )
  } finally {
    carregando.value = false
  }
}

// Solicita o resgate da recompensa
function resgatar(recompensa) {
  if (
    props.resgatando ||
    carregando.value ||
    props.saldo < recompensa.pontos
  ) {
    return
  }

  const confirmou = window.confirm(
    `Deseja trocar ${recompensa.pontos.toLocaleString('pt-BR')} EcoPoints ` +
    `por um vale de ${formatarValor(recompensa.valor)}?`
  )

  if (confirmou) {
    emit('resgatar', recompensa)
  }
}

// Carrega o catálogo ao abrir a página
onMounted(() => {
  carregarDados()
})
</script>

<template>
  <section id="recompensas" class="recompensas">

    <!-- Título da seção -->

    <div class="secao-topo">

      <div>
        <span class="destaque">
          RECICLE E ECONOMIZE
        </span>

        <h2>Recompensas para você</h2>

        <p>
          Transforme seus EcoPoints em descontos
          no mercado.
        </p>
      </div>

      <div class="saldo-disponivel">
        <small>Saldo disponível</small>

        <strong>
          {{ saldo.toLocaleString('pt-BR') }} pts
        </strong>
      </div>

    </div>

    <!-- Supermercado parceiro -->

    <div class="parceiro">

      <div class="parceiro-icone">
        <Store :size="30" />
      </div>

      <div>
        <h3>Supermercado parceiro</h3>

        <p>
          Economize nas suas compras do dia a dia.
        </p>
      </div>

    </div>

    <!-- Carregamento -->

    <div
      v-if="carregando"
      class="status-carregando"
    >
      <div class="spinner"></div>

      Carregando recompensas disponíveis...
    </div>

    <!-- Mensagem de erro -->

    <div
      v-else-if="erro"
      class="status-erro"
      role="alert"
    >
      <p>{{ erro }}</p>

      <button
        type="button"
        @click="carregarDados"
      >
        Tentar novamente
      </button>
    </div>

    <!-- Catálogo vazio -->

    <div
      v-else-if="recompensas.length === 0"
      class="status-vazio"
    >
      Nenhuma recompensa disponível no momento.
    </div>

    <!-- Catálogo de recompensas -->

    <div
      v-else
      class="catalogo"
    >

      <article
        v-for="recompensa in recompensas"
        :key="recompensa.id"
        class="card-recompensa"
      >

        <div class="vale">

          <div class="vale-etiqueta">
            <Gift :size="14" />

            Recompensa EcoPoint
          </div>

          <Ticket :size="44" />

          <span>VALE-DESCONTO</span>

          <strong>
            {{ formatarValor(recompensa.valor) }}
          </strong>

          <small>
            Economize reciclando
          </small>

        </div>

        <div class="card-conteudo">

          <h3>
            Vale de {{ formatarValor(recompensa.valor) }}
          </h3>

          <p>{{ recompensa.parceiro }}</p>

          <div class="divisoria"></div>

          <small>Resgate por</small>

          <strong class="pontos">
            {{ recompensa.pontos.toLocaleString('pt-BR') }}
            pts
          </strong>

          <button
            type="button"
            :disabled="
              resgatando ||
              saldo < recompensa.pontos
            "
            @click="resgatar(recompensa)"
          >
            {{
              resgatando
                ? 'Processando...'
                : saldo >= recompensa.pontos
                  ? 'Resgatar recompensa'
                  : 'Saldo insuficiente'
            }}
          </button>

        </div>

      </article>

    </div>

    <div class="aviso">
      <Info :size="18" />

      <p>
        Os vales são exclusivos para utilização
        no supermercado parceiro do EcoPoint.
      </p>
    </div>

  </section>
</template>

<style scoped>
.recompensas {
  margin-top: 56px;
  scroll-margin-top: 30px;
}

.secao-topo {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 20px;
  margin-bottom: 28px;
}

.destaque {
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 1px;
  color: var(--verde-principal);
}

h2 {
  font-size: 30px;
  color: var(--verde-floresta);
  margin: 10px 0;
}

.secao-topo p {
  color: #627267;
  font-size: 15px;
}

.saldo-disponivel {
  background: #e5f0dd;
  padding: 16px 24px;
  border-radius: 12px;
  display: flex;
  flex-direction: column;
  gap: 6px;
  white-space: nowrap;
}

.saldo-disponivel small {
  color: #627267;
}

.saldo-disponivel strong {
  font-size: 24px;
  color: var(--verde-floresta);
}

/* Supermercado parceiro */

.parceiro {
  display: flex;
  align-items: center;
  gap: 18px;
  background: white;
  border: 1px solid #e0e8dd;
  padding: 22px;
  border-radius: 14px;
  margin-bottom: 24px;
}

.parceiro-icone {
  background: #e5f0dd;
  color: var(--verde-principal);
  border-radius: 12px;
  padding: 15px;
  display: flex;
}

.parceiro h3 {
  color: var(--verde-floresta);
  margin-bottom: 6px;
}

.parceiro p {
  font-size: 14px;
  color: #627267;
}

/* Catálogo de recompensas */

.catalogo {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 24px;
}

.card-recompensa {
  background: white;
  border-radius: 16px;
  border: 1px solid #e0e8dd;
  overflow: hidden;
  transition: 0.25s;
}

.card-recompensa:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 25px #123d2b15;
}

.vale {
  background: linear-gradient(
    135deg,
    #123d2b,
    #206347
  );

  color: var(--verde-lima);
  min-height: 220px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 12px;
  padding: 20px;
}

.card-recompensa:nth-child(even) .vale {
  background: linear-gradient(
    135deg,
    #238b57,
    #176b43
  );
}

.vale-etiqueta {
  display: flex;
  align-items: center;
  gap: 6px;
  background: #ffffff20;
  color: white;
  padding: 6px 10px;
  border-radius: 20px;
  font-size: 10px;
}

.vale span {
  color: white;
  font-size: 12px;
  letter-spacing: 2px;
}

.vale strong {
  font-size: 38px;
  line-height: 1;
  white-space: nowrap;
}

.vale small {
  color: white;
  font-size: 12px;
}

/* Informações de cada recompensa */

.card-conteudo {
  padding: 22px;
  display: flex;
  flex-direction: column;
}

.card-conteudo h3 {
  font-size: 18px;
  color: var(--verde-floresta);
  margin-bottom: 8px;
}

.card-conteudo p,
.card-conteudo small {
  font-size: 13px;
  color: #627267;
}

.divisoria {
  height: 1px;
  background: #e0e8dd;
  margin: 20px 0;
}

.pontos {
  color: var(--verde-principal);
  font-size: 25px;
  margin-top: 6px;
}

.card-conteudo button {
  background: var(--verde-floresta);
  border: none;
  color: white;
  border-radius: 8px;
  padding: 14px 10px;
  margin-top: 22px;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  transition: 0.2s;
}

.card-conteudo button:hover:not(:disabled) {
  background: var(--verde-principal);
}

.card-conteudo button:disabled {
  background: #e8ede6;
  color: #788279;
  cursor: not-allowed;
}

.aviso {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-top: 24px;
  color: #627267;
  font-size: 13px;
}

/* Estados de carregamento */

.status-carregando,
.status-vazio {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
  padding: 30px;
  background: white;
  border: 1px solid #dfe8db;
  border-radius: 12px;
  color: #627267;
  font-size: 14px;
}

.spinner {
  width: 22px;
  height: 22px;
  border: 3px solid #dfe8db;
  border-top-color: var(--verde-principal);
  border-radius: 50%;
  animation: girar 0.8s linear infinite;
}

@keyframes girar {
  to {
    transform: rotate(360deg);
  }
}

/* Mensagem de erro */

.status-erro {
  background: #fef2f2;
  border: 1px solid #fecaca;
  border-radius: 12px;
  padding: 20px;
  color: #b91c1c;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  flex-wrap: wrap;
}

.status-erro button {
  background: #b91c1c;
  color: white;
  border: none;
  border-radius: 8px;
  padding: 10px 16px;
  cursor: pointer;
}

/* Responsividade */

@media (max-width: 1100px) {
  .catalogo {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 600px) {
  .catalogo {
    grid-template-columns: 1fr;
  }

  .secao-topo {
    flex-direction: column;
    align-items: flex-start;
  }
}
</style>
