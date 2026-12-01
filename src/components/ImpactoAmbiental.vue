
<script setup>
import { ref, computed } from 'vue'

import {
  Leaf,
  Recycle,
  PackageCheck,
  Layers,
  Coins,
  Target,
  TrendingUp,
  Info,
  Lightbulb
} from 'lucide-vue-next'

import {
  materiaisImpacto,
  metasReciclagem
} from '../data/impacto.js'

// Recebe as movimentações do App.vue
const props = defineProps({
  movimentacoes: {
    type: Array,
    default: () => []
  }
})

// Meta inicial de reciclagem
const meta = ref(50)

// Padroniza os textos
function normalizar(texto) {
  return String(texto ?? '')
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase()
    .trim()
}

// Converte valores de peso e pontos
function numero(valor) {
  const resultado = typeof valor === 'string'
    ? Number(
        valor
          .replace(/kg|pontos|pts/gi, '')
          .trim()
          .replace(',', '.')
      )
    : Number(valor)

  return Number.isFinite(resultado)
    ? resultado
    : 0
}

// Identifica o material da movimentação
function identificarMaterial(item) {
  const texto = normalizar(
    item.material ||
    item.descricao ||
    item.titulo ||
    ''
  )

  return materiaisImpacto.find(material => {
    const nome = normalizar(material.nome)

    return texto.includes(nome) ||
      (
        nome === 'metais' &&
        texto.includes('metal')
      )
  })?.nome
}

// Seleciona entregas de materiais
const entregas = computed(() => {
  return props.movimentacoes
    .map(item => ({
      ...item,
      materialIdentificado:
        identificarMaterial(item),
      pesoCalculado: numero(
        item.peso ?? item.quantidade
      ),
      pontosCalculados: numero(item.pontos)
    }))
    .filter(item => {
      const tipo = normalizar(item.tipo)
      const status = normalizar(item.status)

      return (
        !['resgate', 'saida', 'debito'].includes(tipo) &&
        !['pendente', 'cancelado', 'recusado'].includes(status) &&
        item.materialIdentificado &&
        item.pesoCalculado > 0 &&
        item.pontosCalculados > 0
      )
    })
})

// Calcula o peso total
const totalReciclado = computed(() => {
  return entregas.value.reduce(
    (total, item) => total + item.pesoCalculado,
    0
  )
})

// Quantidade de entregas
const totalEntregas = computed(() => {
  return entregas.value.length
})

// Total de EcoPoints recebidos
const pontosConquistados = computed(() => {
  return entregas.value.reduce(
    (total, item) => total + item.pontosCalculados,
    0
  )
})

// Agrupa as entregas por material
const materiaisReciclados = computed(() => {
  return materiaisImpacto.map(material => {
    const peso = entregas.value
      .filter(
        item =>
          item.materialIdentificado === material.nome
      )
      .reduce(
        (total, item) => total + item.pesoCalculado,
        0
      )

    const percentual = totalReciclado.value > 0
      ? (peso / totalReciclado.value) * 100
      : 0

    return {
      ...material,
      peso,
      percentual
    }
  })
})

// Quantidade de materiais diferentes
const totalMateriais = computed(() => {
  return materiaisReciclados.value.filter(
    item => item.peso > 0
  ).length
})

// Cria o gráfico circular usando CSS
const grafico = computed(() => {
  if (totalReciclado.value === 0) {
    return '#e3eedc'
  }

  let inicio = 0

  const partes = materiaisReciclados.value
    .filter(item => item.peso > 0)
    .map(item => {
      const fim = inicio + item.percentual

      const trecho =
        `${item.cor} ${inicio}% ${fim}%`

      inicio = fim

      return trecho
    })

  return `conic-gradient(${partes.join(', ')})`
})

// Percentual da meta
const progressoMeta = computed(() => {
  return Math.min(
    (totalReciclado.value / meta.value) * 100,
    100
  )
})

// Quantos kg faltam para a meta
const restanteMeta = computed(() => {
  return Math.max(
    meta.value - totalReciclado.value,
    0
  )
})

// Formata os números no padrão brasileiro
function formatar(valor) {
  return valor.toLocaleString('pt-BR', {
    maximumFractionDigits: 2
  })
}

// Cards de indicadores
const indicadores = computed(() => [
  {
    titulo: 'Materiais destinados à reciclagem',
    valor: `${formatar(totalReciclado.value)} kg`,
    icone: Recycle
  },
  {
    titulo: 'Entregas realizadas',
    valor: formatar(totalEntregas.value),
    icone: PackageCheck
  },
  {
    titulo: 'Tipos de materiais',
    valor: formatar(totalMateriais.value),
    icone: Layers
  },
  {
    titulo: 'EcoPoints conquistados',
    valor: formatar(pontosConquistados.value),
    icone: Coins
  }
])
</script>

<template>
  <section
    id="impacto"
    class="impacto-section"
  >

    <!-- Título da seção -->
    <div class="section-header">

      <span class="eyebrow">
        CADA DESCARTE FAZ A DIFERENÇA
      </span>

      <h2>Meu impacto ambiental</h2>

      <p>
        Acompanhe como suas atitudes ajudam
        a construir um futuro mais sustentável.
      </p>

    </div>

    <!-- Banner sustentável -->
    <div class="impacto-banner">

      <div class="banner-conteudo">

        <span class="banner-tag">
          <TrendingUp :size="16" />
          SEU IMPACTO POSITIVO
        </span>

        <h2>
          O planeta agradece suas atitudes.
        </h2>

        <p>
          Você já destinou
          <strong>
            {{ formatar(totalReciclado) }} kg
          </strong>
          de materiais para reciclagem.
          Continue fazendo a diferença!
        </p>

      </div>

      <div class="banner-ilustracao">

        <div class="circulo-externo">

          <div class="circulo-interno">
            <Leaf :size="80" :stroke-width="1.5" />
          </div>

        </div>

      </div>

    </div>

    <!-- Indicadores -->
    <div class="indicadores-grid">

      <article
        v-for="item in indicadores"
        :key="item.titulo"
        class="indicador-card"
      >

        <div class="indicador-icone">

          <component
            :is="item.icone"
            :size="25"
          />

        </div>

        <h3>{{ item.valor }}</h3>

        <p>{{ item.titulo }}</p>

      </article>

    </div>

    <!-- Gráfico e meta -->
    <div class="impacto-grid">

      <!-- Gráfico circular -->
      <article class="painel">

        <div class="painel-header">

          <div class="painel-icone">
            <Recycle :size="22" />
          </div>

          <div>
            <h3>Materiais reciclados</h3>
            <p>Distribuição por tipo de material</p>
          </div>

        </div>

        <div class="grafico-layout">

          <div
            class="grafico-circular"
            :style="{ background: grafico }"
          >

            <div class="grafico-centro">

              <strong>
                {{ formatar(totalReciclado) }}
              </strong>

              <span>kg recicláveis</span>

            </div>

          </div>

          <div class="legenda">

            <div
              v-for="item in materiaisReciclados"
              :key="item.nome"
              class="legenda-item"
            >

              <span
                class="legenda-cor"
                :style="{ background: item.cor }"
              ></span>

              <span class="legenda-nome">
                {{ item.nome }}
              </span>

              <strong>
                {{ formatar(item.peso) }} kg
              </strong>

            </div>

          </div>

        </div>

        <div class="divisoria"></div>

        <!-- Barras por material -->
        <div class="barras-materiais">

          <div
            v-for="item in materiaisReciclados"
            :key="item.nome"
            class="barra-item"
          >

            <div class="barra-info">

              <span>{{ item.nome }}</span>

              <strong>
                {{ formatar(item.percentual) }}%
              </strong>

            </div>

            <div class="barra-fundo">

              <div
                class="barra-preenchimento"
                :style="{
                  width: item.percentual + '%',
                  background: item.cor
                }"
              ></div>

            </div>

          </div>

        </div>

      </article>

      <!-- Meta sustentável -->
      <article class="painel meta-painel">

        <div class="painel-header">

          <div class="painel-icone">
            <Target :size="24" />
          </div>

          <div>
            <h3>Minha meta sustentável</h3>
            <p>Pequenos passos, grandes mudanças</p>
          </div>

        </div>

        <label
          for="meta-reciclagem"
          class="meta-label"
        >
          Escolha sua meta de reciclagem
        </label>

        <select
          id="meta-reciclagem"
          v-model.number="meta"
          class="meta-select"
        >

          <option
            v-for="item in metasReciclagem"
            :key="item"
            :value="item"
          >
            Reciclar {{ item }} kg
          </option>

        </select>

        <div class="meta-destaque">

          <span>SEU PROGRESSO</span>

          <h2>
            {{ formatar(totalReciclado) }}
            <small>/ {{ meta }} kg</small>
          </h2>

          <div class="meta-barra">

            <div
              class="meta-preenchimento"
              :style="{
                width: progressoMeta + '%'
              }"
            ></div>

          </div>

          <div class="meta-percentual">

            <strong>
              {{ Math.round(progressoMeta) }}%
              concluído
            </strong>

            <Leaf :size="19" />

          </div>

        </div>

        <div
          v-if="restanteMeta > 0"
          class="meta-mensagem"
        >

          <TrendingUp :size="24" />

          <div>

            <strong>
              Continue assim!
            </strong>

            <p>
              Faltam apenas
              {{ formatar(restanteMeta) }} kg
              para conquistar sua meta.
            </p>

          </div>

        </div>

        <div
          v-else
          class="meta-mensagem"
        >

          <PackageCheck :size="26" />

          <div>

            <strong>Parabéns!</strong>

            <p>
              Você alcançou sua meta sustentável.
              Que tal escolher um novo desafio?
            </p>

          </div>

        </div>

        <div class="dica">

          <Lightbulb :size="23" />

          <div>

            <strong>Dica sustentável</strong>

            <p>
              Separe os materiais recicláveis
              dos resíduos orgânicos. Isso facilita
              o trabalho das cooperativas e
              contribui para uma reciclagem eficiente.
            </p>

          </div>

        </div>

      </article>

    </div>

    <!-- Orientações de descarte -->
    <div class="dicas-section">

      <h3>Recicle de forma consciente</h3>

      <p>
        Cuidados simples fazem toda a diferença.
      </p>

      <div class="dicas-grid">

        <article
          v-for="item in materiaisImpacto"
          :key="item.nome"
          class="dica-card"
        >

          <div class="dica-icone">
            <Recycle :size="23" />
          </div>

          <h4>{{ item.nome }}</h4>

          <p>{{ item.dica }}</p>

        </article>

      </div>

    </div>

    <!-- Nota metodológica -->
    <div class="aviso-impacto">

      <Info :size="19" />

      <p>
        Os indicadores são calculados com base
        nas entregas registradas no protótipo.
        O peso representa materiais destinados
        à reciclagem, não a confirmação do
        processamento industrial.
      </p>

    </div>

  </section>
</template>

<style scoped>
.impacto-section {
  max-width: 1280px;
  margin: 0 auto;
  padding: 48px 24px;
  scroll-margin-top: 30px;
}

/* Título */

.section-header {
  margin-bottom: 26px;
}

.eyebrow {
  color: #218653;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 1.2px;
}

.section-header h2 {
  color: #123d2b;
  font-size: 30px;
  margin: 8px 0;
}

.section-header p {
  color: #627267;
  font-size: 14px;
}

/* Banner */

.impacto-banner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 30px;
  background: linear-gradient(
    120deg,
    #123d2b,
    #205d40
  );
  border-radius: 18px;
  padding: 40px;
  color: white;
  overflow: hidden;
  margin-bottom: 24px;
}

.banner-conteudo {
  max-width: 620px;
}

.banner-tag {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  color: #bce36d;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 1px;
}

.banner-conteudo h2 {
  color: white;
  font-size: 32px;
  line-height: 1.2;
  margin: 16px 0;
}

.banner-conteudo p {
  color: #dce9dd;
  font-size: 14px;
  line-height: 1.7;
}

.banner-conteudo strong {
  color: #bce36d;
}

.circulo-externo {
  width: 180px;
  height: 180px;
  border: 1px solid #ffffff25;
  background: #ffffff08;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
}

.circulo-interno {
  width: 140px;
  height: 140px;
  border-radius: 50%;
  background: #ffffff12;
  color: #bce36d;
  display: flex;
  align-items: center;
  justify-content: center;
}

/* Indicadores */

.indicadores-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 18px;
  margin-bottom: 24px;
}

.indicador-card {
  padding: 24px;
  background: white;
  border: 1px solid #dbe5d6;
  border-radius: 14px;
  transition: 0.2s;
}

.indicador-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 24px #123d2b0d;
}

.indicador-icone {
  width: 48px;
  height: 48px;
  background: #e3eedc;
  color: #218653;
  border-radius: 11px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.indicador-card h3 {
  font-size: 29px;
  color: #123d2b;
  margin: 18px 0 7px;
}

.indicador-card p {
  font-size: 12px;
  color: #627267;
  line-height: 1.5;
}

/* Painéis */

.impacto-grid {
  display: grid;
  grid-template-columns: 1.2fr 1fr;
  gap: 24px;
}

.painel {
  background: white;
  border: 1px solid #dbe5d6;
  border-radius: 16px;
  padding: 25px;
  min-width: 0;
}

.painel-header {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 28px;
}

.painel-icone {
  padding: 12px;
  display: flex;
  background: #e3eedc;
  border-radius: 10px;
  color: #218653;
}

.painel-header h3 {
  color: #123d2b;
  font-size: 17px;
  margin: 0 0 5px;
}

.painel-header p {
  color: #627267;
  font-size: 12px;
  margin: 0;
}

/* Gráfico circular */

.grafico-layout {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 25px;
}

.grafico-circular {
  width: 175px;
  height: 175px;
  border-radius: 50%;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
}

.grafico-centro {
  width: 130px;
  height: 130px;
  background: white;
  border-radius: 50%;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
}

.grafico-centro strong {
  color: #123d2b;
  font-size: 30px;
}

.grafico-centro span {
  color: #627267;
  font-size: 11px;
}

.legenda {
  display: flex;
  flex-direction: column;
  gap: 16px;
  flex: 1;
}

.legenda-item {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 12px;
}

.legenda-cor {
  height: 12px;
  width: 12px;
  border-radius: 3px;
  flex-shrink: 0;
}

.legenda-nome {
  color: #627267;
  flex: 1;
}

.legenda-item strong {
  color: #123d2b;
  white-space: nowrap;
}

.divisoria {
  height: 1px;
  background: #e5ece2;
  margin: 28px 0;
}

/* Barras */

.barras-materiais {
  display: flex;
  flex-direction: column;
  gap: 17px;
}

.barra-info {
  display: flex;
  justify-content: space-between;
  color: #123d2b;
  font-size: 12px;
  margin-bottom: 7px;
}

.barra-fundo {
  height: 9px;
  background: #edf2e9;
  border-radius: 20px;
  overflow: hidden;
}

.barra-preenchimento {
  height: 100%;
  border-radius: 20px;
  transition: width 0.4s;
}

/* Meta sustentável */

.meta-label {
  display: block;
  color: #123d2b;
  font-size: 12px;
  font-weight: 600;
  margin-bottom: 10px;
}

.meta-select {
  width: 100%;
  padding: 13px;
  background: #f3f7f0;
  border: 1px solid #dbe5d6;
  border-radius: 8px;
  color: #123d2b;
  font-size: 14px;
  cursor: pointer;
}

.meta-destaque {
  background: #123d2b;
  padding: 24px;
  border-radius: 12px;
  margin-top: 24px;
  color: white;
}

.meta-destaque > span {
  font-size: 11px;
  letter-spacing: 1px;
  color: #bce36d;
  font-weight: 700;
}

.meta-destaque h2 {
  font-size: 32px;
  margin: 15px 0;
  color: white;
}

.meta-destaque small {
  font-size: 18px;
  color: #b7ccb6;
  font-weight: 400;
}

.meta-barra {
  height: 12px;
  background: #ffffff25;
  border-radius: 20px;
  overflow: hidden;
}

.meta-preenchimento {
  height: 100%;
  background: #bce36d;
  border-radius: 20px;
  transition: width 0.4s;
}

.meta-percentual {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-top: 14px;
  font-size: 13px;
  color: #bce36d;
}

.meta-mensagem {
  display: flex;
  align-items: center;
  gap: 12px;
  background: #e3eedc;
  color: #218653;
  border-radius: 10px;
  padding: 18px;
  margin-top: 20px;
}

.meta-mensagem svg,
.dica svg {
  flex-shrink: 0;
}

.meta-mensagem strong,
.dica strong {
  font-size: 13px;
}

.meta-mensagem p,
.dica p {
  font-size: 12px;
  line-height: 1.6;
  margin: 6px 0 0;
}

.dica {
  display: flex;
  align-items: flex-start;
  gap: 12px;
  background: #f3f7f0;
  border-radius: 10px;
  padding: 18px;
  margin-top: 20px;
  color: #45634d;
}

/* Dicas de descarte */

.dicas-section {
  margin-top: 35px;
}

.dicas-section > h3 {
  font-size: 21px;
  color: #123d2b;
  margin-bottom: 7px;
}

.dicas-section > p {
  color: #627267;
  font-size: 13px;
}

.dicas-grid {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 14px;
  margin-top: 20px;
}

.dica-card {
  background: white;
  border: 1px solid #dbe5d6;
  border-radius: 12px;
  padding: 18px;
}

.dica-icone {
  color: #218653;
  background: #e3eedc;
  padding: 10px;
  border-radius: 8px;
  display: inline-flex;
}

.dica-card h4 {
  color: #123d2b;
  font-size: 15px;
  margin: 12px 0 8px;
}

.dica-card p {
  color: #627267;
  font-size: 12px;
  line-height: 1.6;
}

/* Aviso */

.aviso-impacto {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  background: #e3eedc;
  border-radius: 8px;
  padding: 16px;
  color: #476553;
  margin-top: 24px;
  font-size: 12px;
}

.aviso-impacto svg {
  flex-shrink: 0;
}

.aviso-impacto p {
  margin: 0;
  line-height: 1.6;
}

/* Responsividade */

@media (max-width: 1000px) {
  .indicadores-grid {
    grid-template-columns: repeat(2, 1fr);
  }

  .impacto-grid {
    grid-template-columns: 1fr;
  }

  .dicas-grid {
    grid-template-columns: repeat(3, 1fr);
  }
}

@media (max-width: 600px) {
  .impacto-section {
    padding: 30px 15px;
  }

  .impacto-banner {
    padding: 25px;
  }

  .banner-conteudo h2 {
    font-size: 25px;
  }

  .banner-ilustracao {
    display: none;
  }

  .indicadores-grid {
    gap: 10px;
  }

  .indicador-card {
    padding: 16px;
  }

  .indicador-card h3 {
    font-size: 23px;
  }

  .grafico-layout {
    flex-direction: column;
  }

  .legenda {
    width: 100%;
  }

  .dicas-grid {
    grid-template-columns: repeat(2, 1fr);
  }

  .painel {
    padding: 20px;
  }
}
</style>
