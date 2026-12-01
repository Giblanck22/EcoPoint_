
<script setup>
import { computed } from 'vue'

import {
  Wallet,
  Recycle,
  PackageCheck,
  Gift,
  MapPin,
  Calculator,
  Leaf,
  ArrowDownLeft,
  ArrowUpRight,
  ArrowRight,
  LayoutDashboard
} from 'lucide-vue-next'

// Recebe as informações do App.vue
const props = defineProps({
  saldo: {
    type: Number,
    default: 0
  },

  movimentacoes: {
    type: Array,
    default: () => []
  },

  nomeUsuario: {
    type: String,
    default: 'reciclador'
  }
})

// Identifica entregas de materiais
const entregas = computed(() => {
  return props.movimentacoes.filter(item => {
    const texto = `
      ${item.titulo || ''}
      ${item.descricao || ''}
      ${item.material || ''}
    `
      .normalize('NFD')
      .replace(/[\u0300-\u036f]/g, '')
      .toLowerCase()

    const possuiMaterial =
      /papel|vidro|plastico|metal|aluminio/.test(texto)

    const status = String(item.status || '')
      .toLowerCase()

    return Number(item.pontos) > 0 &&
      possuiMaterial &&
      !['pendente', 'cancelado', 'recusado'].includes(status)
  })
})

// Identifica recompensas resgatadas
const resgates = computed(() => {
  return props.movimentacoes.filter(item => {
    return Number(item.pontos) < 0 &&
      /resgate|recompensa|desconto|vale/i.test(
        `${item.tipo || ''} ${item.titulo || ''} ${item.descricao || ''}`
      )
  })
})

// Identifica o peso de cada entrega
function obterPeso(item) {
  const pesoDireto = item.peso ?? item.quantidade

  if (pesoDireto != null) {
    const peso = Number(
      String(pesoDireto)
        .replace(/kg/gi, '')
        .replace(',', '.')
        .trim()
    )

    if (Number.isFinite(peso) && peso > 0) {
      return peso
    }
  }

  const texto = `
    ${item.titulo || ''}
    ${item.descricao || ''}
  `

  const resultado = texto.match(
    /(\d+(?:[,.]\d+)?)\s*kg/i
  )

  return resultado
    ? Number(resultado[1].replace(',', '.'))
    : 0
}

// Soma os materiais entregues
const totalReciclado = computed(() => {
  return entregas.value.reduce(
    (total, item) => total + obterPeso(item),
    0
  )
})

// Quantidade de entregas
const totalEntregas = computed(() => {
  return entregas.value.length
})

// Calcula o valor dos descontos resgatados
// Regra atual: 100 EcoPoints = R$ 1
const totalDescontos = computed(() => {
  const pontosUtilizados = resgates.value.reduce(
    (total, item) => total + Math.abs(Number(item.pontos)),
    0
  )

  return pontosUtilizados / 100
})

// Últimas movimentações
const ultimasMovimentacoes = computed(() => {
  return props.movimentacoes.slice(0, 3)
})

// Formatação de números
function formatarNumero(valor) {
  return Number(valor).toLocaleString('pt-BR', {
    maximumFractionDigits: 2
  })
}

// Formatação monetária
function formatarMoeda(valor) {
  return Number(valor).toLocaleString('pt-BR', {
    style: 'currency',
    currency: 'BRL'
  })
}

// Indicadores do Dashboard
const indicadores = computed(() => [
  {
    titulo: 'Materiais entregues',
    valor: `${formatarNumero(totalReciclado.value)} kg`,
    icone: Recycle
  },
  {
    titulo: 'Entregas realizadas',
    valor: formatarNumero(totalEntregas.value),
    icone: PackageCheck
  },
  {
    titulo: 'Descontos resgatados',
    valor: formatarMoeda(totalDescontos.value),
    icone: Gift
  }
])

// Atalhos para as seções da aplicação
const atalhos = [
  {
    titulo: 'Encontrar EcoHubs',
    descricao: 'Encontre pontos de descarte',
    icone: MapPin,
    destino: '#ecohubs'
  },
  {
    titulo: 'Recompensas',
    descricao: 'Troque pontos por descontos',
    icone: Gift,
    destino: '#recompensas'
  },
  {
    titulo: 'Simular EcoPoints',
    descricao: 'Descubra quanto pode ganhar',
    icone: Calculator,
    destino: '#ecopoints'
  },
  {
    titulo: 'Meu impacto',
    descricao: 'Acompanhe sua contribuição',
    icone: Leaf,
    destino: '#impacto'
  }
]
</script>

<template>
  <section id="dashboard" class="dashboard-section">

    <!-- Saudação -->
    <div class="dashboard-header">

      <span class="eyebrow">
        <LayoutDashboard :size="15" />
        MINHA CONTA
      </span>

      <h2>Olá, {{ nomeUsuario }}! 👋</h2>

      <p>
        Confira seu progresso e continue
        transformando atitudes em recompensas.
      </p>

    </div>

    <!-- Saldo e indicadores -->
    <div class="resumo-grid">

      <!-- Card de saldo -->
      <article class="saldo-card">

        <div class="saldo-topo">

          <span>Seu saldo disponível</span>

          <div class="wallet-icon">
            <Wallet :size="26" />
          </div>

        </div>

        <div class="saldo-valor">

          {{ formatarNumero(saldo) }}

          <span>EcoPoints</span>

        </div>

        <p>
          Transforme seus pontos em descontos
          nas suas próximas compras.
        </p>

        <div class="saldo-acoes">

          <a
            href="#recompensas"
            class="btn-resgatar"
          >
            Resgatar pontos
            <ArrowRight :size="17" />
          </a>

          <a
            href="#extrato"
            class="btn-extrato"
          >
            Ver extrato
          </a>

        </div>

      </article>

      <!-- Indicadores -->
      <div class="indicadores">

        <article
          v-for="item in indicadores"
          :key="item.titulo"
          class="indicador-card"
        >

          <div class="indicador-icon">

            <component
              :is="item.icone"
              :size="25"
            />

          </div>

          <div>

            <h3>{{ item.valor }}</h3>

            <p>{{ item.titulo }}</p>

          </div>

        </article>

      </div>

    </div>

    <!-- Atalhos rápidos -->
    <div class="atalhos-section">

      <h3>O que você deseja fazer?</h3>

      <div class="atalhos-grid">

        <a
          v-for="item in atalhos"
          :key="item.titulo"
          :href="item.destino"
          class="atalho-card"
        >

          <div class="atalho-topo">

            <div class="atalho-icon">

              <component
                :is="item.icone"
                :size="26"
              />

            </div>

            <ArrowUpRight
              :size="17"
              class="atalho-seta"
            />

          </div>

          <h4>{{ item.titulo }}</h4>

          <p>{{ item.descricao }}</p>

        </a>

      </div>

    </div>

    <!-- Movimentações e impacto -->
    <div class="detalhes-grid">

      <!-- Últimas movimentações -->
      <article class="movimentacoes-card">

        <div class="painel-header">

          <div>

            <h3>Últimas movimentações</h3>

            <p>Acompanhe suas atividades recentes</p>

          </div>

          <a href="#extrato">
            Ver extrato
            <ArrowRight :size="15" />
          </a>

        </div>

        <div
          v-if="ultimasMovimentacoes.length > 0"
          class="movimentacoes-lista"
        >

          <div
            v-for="item in ultimasMovimentacoes"
            :key="item.id"
            class="movimentacao"
          >

            <div
              class="movimentacao-icon"
              :class="{
                saida: Number(item.pontos) < 0
              }"
            >

              <ArrowDownLeft
                v-if="Number(item.pontos) > 0"
                :size="22"
              />

              <Gift
                v-else-if="Number(item.pontos) < 0"
                :size="22"
              />

              <Wallet
                v-else
                :size="22"
              />

            </div>

            <div class="movimentacao-info">

              <strong>{{ item.titulo }}</strong>

              <p>{{ item.descricao }}</p>

              <small>{{ item.data }}</small>

            </div>

            <span
              class="movimentacao-pontos"
              :class="{
                negativo: Number(item.pontos) < 0
              }"
            >

              {{ Number(item.pontos) > 0 ? '+' : '' }}
              {{ formatarNumero(item.pontos) }} pts

            </span>

          </div>

        </div>

        <div
          v-else
          class="vazio"
        >
          <Recycle :size="35" />

          <p>Você ainda não possui movimentações.</p>

          <a href="#ecohubs">
            Encontre seu primeiro EcoHub
          </a>
        </div>

      </article>

      <!-- Resumo de impacto ambiental -->
      <article class="impacto-card">

        <div class="impacto-icon">
          <Leaf :size="32" />
        </div>

        <span class="impacto-tag">
          SUA JORNADA SUSTENTÁVEL
        </span>

        <h3>
          Pequenas atitudes.
          Grandes mudanças.
        </h3>

        <div class="impacto-numero">

          {{ formatarNumero(totalReciclado) }}

          <span>kg</span>

        </div>

        <p>
          de materiais destinados à reciclagem.
          Cada entrega contribui para um futuro
          mais sustentável.
        </p>

        <a
          href="#impacto"
          class="impacto-link"
        >
          Acompanhar meu impacto
          <ArrowRight :size="18" />
        </a>

      </article>

    </div>

  </section>
</template>

<style scoped>
.dashboard-section {
  max-width: 1280px;
  margin: 0 auto;
  padding: 40px 24px;
  scroll-margin-top: 30px;
}

/* Cabeçalho */

.dashboard-header {
  margin-bottom: 26px;
}

.eyebrow {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  color: #218653;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 1.2px;
}

.dashboard-header h2 {
  font-size: 32px;
  color: #123d2b;
  margin: 10px 0;
}

.dashboard-header p {
  font-size: 14px;
  color: #627267;
}

/* Resumo principal */

.resumo-grid {
  display: grid;
  grid-template-columns: 1.2fr 1fr;
  gap: 22px;
}

/* Card de saldo */

.saldo-card {
  background: linear-gradient(
    135deg,
    #123d2b,
    #205d40
  );

  position: relative;
  overflow: hidden;
  color: white;
  border-radius: 18px;
  padding: 30px;
}

.saldo-card::after {
  content: '';
  position: absolute;
  width: 260px;
  height: 260px;
  border: 40px solid #ffffff08;
  border-radius: 50%;
  top: -100px;
  right: -110px;
  pointer-events: none;
}

.saldo-topo {
  display: flex;
  justify-content: space-between;
  align-items: center;
  position: relative;
  z-index: 1;
}

.saldo-topo > span {
  color: #dce9dd;
  font-size: 14px;
}

.wallet-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 48px;
  height: 48px;
  background: #ffffff12;
  border-radius: 12px;
  color: #bce36d;
}

.saldo-valor {
  font-size: 52px;
  font-weight: 700;
  letter-spacing: -1.5px;
  color: #bce36d;
  margin: 22px 0 12px;
  position: relative;
  z-index: 1;
}

.saldo-valor span {
  font-size: 19px;
  font-weight: 500;
  letter-spacing: 0;
}

.saldo-card > p {
  color: #dce9dd;
  font-size: 13px;
  line-height: 1.6;
  max-width: 350px;
}

.saldo-acoes {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  margin-top: 25px;
  position: relative;
  z-index: 1;
}

.saldo-acoes a {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  text-decoration: none;
  font-size: 13px;
  font-weight: 600;
  border-radius: 8px;
  padding: 13px 18px;
  transition: 0.2s;
}

.btn-resgatar {
  background: #bce36d;
  color: #123d2b;
}

.btn-resgatar:hover {
  background: #d0ed99;
}

.btn-extrato {
  color: white;
  border: 1px solid #ffffff50;
  background: #ffffff08;
}

.btn-extrato:hover {
  background: #ffffff20;
}

/* Indicadores */

.indicadores {
  display: grid;
  grid-template-rows: repeat(3, 1fr);
  gap: 12px;
}

.indicador-card {
  display: flex;
  align-items: center;
  gap: 16px;
  background: white;
  border: 1px solid #dbe5d6;
  border-radius: 13px;
  padding: 18px 22px;
  transition: 0.2s;
}

.indicador-card:hover {
  border-color: #92b991;
}

.indicador-icon {
  width: 50px;
  height: 50px;
  border-radius: 12px;
  background: #e3eedc;
  color: #218653;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.indicador-card h3 {
  color: #123d2b;
  font-size: 25px;
  margin: 0 0 5px;
}

.indicador-card p {
  color: #627267;
  font-size: 12px;
  margin: 0;
}

/* Atalhos */

.atalhos-section {
  margin-top: 32px;
}

.atalhos-section > h3 {
  color: #123d2b;
  font-size: 20px;
  margin-bottom: 18px;
}

.atalhos-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
}

.atalho-card {
  text-decoration: none;
  background: white;
  border: 1px solid #dbe5d6;
  border-radius: 13px;
  padding: 20px;
  transition: 0.2s;
}

.atalho-card:hover {
  transform: translateY(-4px);
  border-color: #218653;
  box-shadow: 0 7px 20px #123d2b0d;
}

.atalho-topo {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.atalho-icon {
  background: #e3eedc;
  color: #218653;
  width: 48px;
  height: 48px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.atalho-seta {
  color: #8ca691;
}

.atalho-card h4 {
  color: #123d2b;
  font-size: 15px;
  margin: 16px 0 8px;
}

.atalho-card p {
  color: #627267;
  font-size: 12px;
  line-height: 1.6;
}

/* Painéis inferiores */

.detalhes-grid {
  display: grid;
  grid-template-columns: 1.4fr 1fr;
  gap: 22px;
  margin-top: 25px;
}

.movimentacoes-card {
  border: 1px solid #dbe5d6;
  background: white;
  border-radius: 15px;
  padding: 24px;
  min-width: 0;
}

.painel-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 15px;
  margin-bottom: 20px;
}

.painel-header h3 {
  color: #123d2b;
  font-size: 17px;
  margin: 0 0 6px;
}

.painel-header p {
  color: #627267;
  font-size: 12px;
  margin: 0;
}

.painel-header a {
  color: #218653;
  display: flex;
  align-items: center;
  gap: 5px;
  font-size: 12px;
  font-weight: 600;
  text-decoration: none;
  white-space: nowrap;
}

.movimentacao {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 18px 0;
  border-bottom: 1px solid #e5ece2;
}

.movimentacao:last-child {
  border-bottom: none;
}

.movimentacao-icon {
  background: #e3eedc;
  color: #218653;
  width: 42px;
  height: 42px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.movimentacao-icon.saida {
  background: #faf3e5;
  color: #a66a19;
}

.movimentacao-info {
  flex: 1;
  min-width: 0;
}

.movimentacao-info strong {
  color: #123d2b;
  font-size: 13px;
}

.movimentacao-info p {
  color: #627267;
  font-size: 12px;
  margin: 5px 0;
}

.movimentacao-info small {
  color: #89958d;
  font-size: 11px;
}

.movimentacao-pontos {
  color: #218653;
  font-size: 13px;
  font-weight: 700;
  white-space: nowrap;
}

.movimentacao-pontos.negativo {
  color: #a66a19;
}

/* Impacto ambiental */

.impacto-card {
  background: #e3eedc;
  border: 1px solid #cddfc6;
  border-radius: 15px;
  padding: 28px;
  display: flex;
  flex-direction: column;
  align-items: flex-start;
}

.impacto-icon {
  background: #123d2b;
  color: #bce36d;
  padding: 12px;
  display: flex;
  border-radius: 12px;
  margin-bottom: 20px;
}

.impacto-tag {
  color: #218653;
  font-size: 10px;
  font-weight: 700;
  letter-spacing: 1px;
}

.impacto-card h3 {
  color: #123d2b;
  font-size: 23px;
  line-height: 1.3;
  margin: 12px 0;
}

.impacto-numero {
  color: #123d2b;
  font-size: 42px;
  font-weight: 700;
  margin: 8px 0;
}

.impacto-numero span {
  font-size: 22px;
  font-weight: 500;
}

.impacto-card p {
  color: #476553;
  font-size: 13px;
  line-height: 1.7;
  margin-bottom: 24px;
}

.impacto-link {
  display: flex;
  align-items: center;
  gap: 8px;
  color: #123d2b;
  text-decoration: none;
  font-size: 13px;
  font-weight: 700;
  margin-top: auto;
}

.impacto-link:hover {
  color: #218653;
}

/* Estado vazio */

.vazio {
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  padding: 30px 10px;
  color: #627267;
  gap: 12px;
  font-size: 13px;
}

.vazio a {
  text-decoration: none;
  color: #218653;
  font-weight: 600;
}

/* Responsividade */

@media (max-width: 1000px) {
  .atalhos-grid {
    grid-template-columns: repeat(2, 1fr);
  }

  .detalhes-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 700px) {
  .dashboard-section {
    padding: 25px 15px;
  }

  .resumo-grid {
    grid-template-columns: 1fr;
  }

  .dashboard-header h2 {
    font-size: 26px;
  }

  .saldo-valor {
    font-size: 40px;
  }

  .saldo-card {
    padding: 24px;
  }

  .atalhos-grid {
    gap: 10px;
  }

  .atalho-card {
    padding: 15px;
  }

  .movimentacoes-card {
    padding: 16px;
  }

  .movimentacao {
    flex-wrap: wrap;
  }
}
</style>
