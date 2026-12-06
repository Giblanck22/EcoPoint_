<script setup>
import {
  ref,
  computed,
  onMounted,
  onUnmounted,
  watch
} from 'vue'

import {
  MapPin,
  Search,
  Clock,
  Navigation,
  Recycle,
  Info
} from 'lucide-vue-next'

import L from 'leaflet'
import 'leaflet/dist/leaflet.css'

import { ecohubs, carregarEcoHubs } from '../data/ecohubs.js'

// Pesquisa e filtros
const busca = ref('')
const material = ref('Todos')

// Categorias de materiais
const categorias = computed(() => [
  'Todos',
  ...new Set(ecohubs.flatMap(hub => hub.materiais))
])

const carregando = ref(true)
const erro = ref('')

async function carregarDados() {
  carregando.value = true
  erro.value = ''
  try {
    await carregarEcoHubs()
    if (!categorias.value.includes(material.value)) material.value = 'Todos'
  } catch (error) {
    erro.value = error.message
  } finally {
    carregando.value = false
  }
}

// Configurações do mapa
const mapaElemento = ref(null)

let mapa = null
let camadaMarcadores = null

const marcadores = new Map()

// Remove acentos para facilitar a pesquisa
function normalizar(texto) {
  return String(texto ?? '')
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase()
    .trim()
}

// Filtra os pontos de descarte
const ecohubsFiltrados = computed(() => {
  const termo = normalizar(busca.value)

  return ecohubs.filter(hub => {
    const texto = normalizar(`
      ${hub.nome}
      ${hub.endereco}
      ${hub.bairro}
      ${hub.cidade}
      ${hub.estado}
      ${hub.cep}
    `)

    const buscaCep =
      /^\d{5}-?\d{0,3}$/.test(termo) &&
      String(hub.cep ?? '')
        .replace(/\D/g, '')
        .includes(termo.replace(/\D/g, ''))

    const correspondeBusca =
      texto.includes(termo) || buscaCep

    const correspondeMaterial =
      material.value === 'Todos' ||
      hub.materiais.includes(material.value)

    return correspondeBusca &&
      correspondeMaterial
  })
})

// Verifica as coordenadas
function temCoordenadas(hub) {
  return Number.isFinite(hub.latitude) &&
    Number.isFinite(hub.longitude)
}

// Organiza o endereço completo
function enderecoCompleto(hub) {
  return [
    hub.endereco,
    hub.bairro,
    hub.cidade,
    hub.estado,
    hub.cep,
    'Brasil'
  ].filter(Boolean).join(', ')
}

// Abre o endereço no Google Maps
function abrirLocalizacao(hub) {
  const endereco = encodeURIComponent(
    enderecoCompleto(hub)
  )

  window.open(
    `https://www.google.com/maps/search/?api=1&query=${endereco}`,
    '_blank',
    'noopener,noreferrer'
  )
}

// Abre uma rota no Google Maps
function comoChegar(hub) {
  const destino = encodeURIComponent(
    enderecoCompleto(hub)
  )

  window.open(
    `https://www.google.com/maps/dir/?api=1&destination=${destino}`,
    '_blank',
    'noopener,noreferrer'
  )
}

// Ícone personalizado do EcoPoint
const iconeEcoHub = L.divIcon({
  className: 'ecohub-marker',

  html: `
    <div style="
      width: 38px;
      height: 38px;
      background: #123d2b;
      border: 3px solid white;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      color: #bee36e;
      font-size: 23px;
      box-shadow: 0 3px 10px #0003;
    ">
      ♻
    </div>
  `,

  iconSize: [38, 38],
  iconAnchor: [19, 19],
  popupAnchor: [0, -22]
})

// Atualiza os marcadores do mapa
function atualizarMarcadores() {
  if (!mapa || !camadaMarcadores) return

  camadaMarcadores.clearLayers()
  marcadores.clear()

  const pontos = []

  ecohubsFiltrados.value.forEach(hub => {
    if (!temCoordenadas(hub)) return

    const posicao = [
      hub.latitude,
      hub.longitude
    ]

    // Conteúdo do popup
    const conteudo = document.createElement('div')

    const titulo = document.createElement('strong')

    titulo.textContent = hub.nome

    const endereco = document.createElement('p')

    endereco.textContent = enderecoCompleto(hub)

    conteudo.append(titulo, endereco)

    // Indicação de localização aproximada
    if (hub.localizacaoAproximada) {
      const aviso = document.createElement('p')

      aviso.textContent = 'Localização aproximada'
      aviso.style.color = '#a66a19'
      aviso.style.fontSize = '11px'

      conteudo.appendChild(aviso)
    }

    // Criação do marcador
    const marcador = L.marker(posicao, {
      icon: iconeEcoHub
    })
      .bindPopup(conteudo)
      .addTo(camadaMarcadores)

    marcadores.set(hub.id, marcador)

    pontos.push(posicao)
  })

  // Ajusta o mapa para mostrar os pontos
  if (pontos.length > 0) {
    mapa.fitBounds(pontos, {
      padding: [45, 45],
      maxZoom: 15
    })
  }
}

// Centraliza o mapa no EcoHub selecionado
function localizarHub(hub) {
  if (!mapa || !temCoordenadas(hub)) {
    abrirLocalizacao(hub)
    return
  }

  mapa.flyTo(
    [hub.latitude, hub.longitude],
    16,
    {
      duration: 1.2
    }
  )

  const marcador = marcadores.get(hub.id)

  if (marcador) {
    marcador.openPopup()
  }
}

// Limpa os filtros
function limparFiltros() {
  busca.value = ''
  material.value = 'Todos'
}

// Inicializa o mapa
onMounted(() => {
  mapa = L.map(mapaElemento.value)
    .setView([-23.4543, -46.5337], 12)

  L.tileLayer(
    'https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',
    {
      attribution: '&copy; OpenStreetMap contributors',
      maxZoom: 19
    }
  ).addTo(mapa)

  camadaMarcadores = L.layerGroup().addTo(mapa)

  atualizarMarcadores()
  carregarDados()
})

// Atualiza os marcadores ao pesquisar
watch(ecohubsFiltrados, atualizarMarcadores)

// Remove o mapa ao desmontar o componente
onUnmounted(() => {
  if (mapa) {
    mapa.remove()
    mapa = null
  }

  marcadores.clear()
})
</script>

<template>
  <section id="ecohubs" class="ecohubs-section">

    <!-- Título da seção -->
    <div class="section-header">

      <span class="eyebrow">
        DESCARTE CONSCIENTE
      </span>

      <h2>Encontre um EcoHub</h2>

      <p>
        Descubra onde entregar seus materiais
        recicláveis em Guarulhos.
      </p>

    </div>

    <!-- Pesquisa e filtros -->
    <div class="filtros">

      <div class="campo-busca">

        <Search :size="20" />

        <input
          v-model="busca"
          aria-label="Pesquisar EcoHub"
          placeholder="Busque por rua, bairro ou CEP..."
        />

      </div>

      <select
        v-model="material"
        aria-label="Filtrar por material"
      >
        <option
          v-for="item in categorias"
          :key="item"
          :value="item"
        >
          {{ item === 'Todos'
            ? 'Todos os materiais'
            : item }}
        </option>
      </select>

    </div>

    <!-- Quantidade de resultados -->
    <div class="resultado">

      <MapPin :size="17" />

      {{ carregando ? 'Carregando EcoHubs...' : erro ? 'Falha ao consultar EcoHubs' : `${ecohubsFiltrados.length} pontos encontrados` }}

    </div>

    <div class="ecohubs-layout">

      <!-- Lista de EcoHubs -->
      <div class="hubs-lista">

        <article
          v-for="hub in ecohubsFiltrados"
          :key="hub.id"
          class="hub-card"
        >

          <!-- Nome da unidade -->
          <div class="hub-header">

            <div class="hub-icon">
              <Recycle :size="26" />
            </div>

            <div>
              <h3>{{ hub.nome }}</h3>
              <span>Ponto de descarte</span>
            </div>

          </div>

          <!-- Endereço completo -->
          <div class="hub-info">

            <MapPin :size="19" />

            <div class="endereco">

              <strong>
                {{ hub.endereco }}
              </strong>

              <p>
                {{ hub.bairro }} -
                {{ hub.cidade }}, {{ hub.estado }}
              </p>

              <p>
                CEP: {{ hub.cep || 'A confirmar' }}
              </p>

            </div>

          </div>

          <!-- Horário -->
          <div class="hub-info">

            <Clock :size="18" />

            <p>{{ hub.horario }}</p>

          </div>

          <!-- Materiais -->
          <div class="materiais">

            <strong>
              Materiais previstos no projeto
            </strong>

            <div class="tags">

              <span
                v-for="item in hub.materiais"
                :key="item"
              >
                {{ item }}
              </span>

            </div>

          </div>

          <!-- Aviso sobre coordenadas -->
          <div
            v-if="hub.localizacaoAproximada"
            class="aviso-localizacao"
          >
            <Info :size="14" />
            Localização aproximada no mapa
          </div>

          <!-- Botões -->
          <div class="hub-acoes">

            <button
              class="btn-localizar"
              @click="localizarHub(hub)"
            >
              <MapPin :size="16" />

              {{ temCoordenadas(hub)
                ? 'Localizar no mapa'
                : 'Ver no Maps' }}

            </button>

            <button
              class="btn-rota"
              @click="comoChegar(hub)"
            >
              <Navigation :size="16" />
              Como chegar
            </button>

          </div>

        </article>

        <div v-if="carregando" class="sem-resultados" role="status">
          <p>Carregando pontos de coleta...</p>
        </div>
        <div v-else-if="erro" class="sem-resultados" role="alert">
          <h3>Não foi possível carregar os EcoHubs</h3>
          <p>{{ erro }}</p>
          <button @click="carregarDados">Tentar novamente</button>
        </div>

        <!-- Pesquisa sem resultados -->
        <div
          v-if="!carregando && !erro && ecohubsFiltrados.length === 0"
          class="sem-resultados"
        >

          <Search :size="30" />

          <h3>Nenhum EcoHub encontrado</h3>

          <p>Tente pesquisar outro endereço.</p>

          <button @click="limparFiltros">
            Limpar filtros
          </button>

        </div>

      </div>

      <!-- Mapa interativo -->
      <div class="mapa-container">

        <div class="mapa-header">

          <MapPin :size="20" />

          <h3>Mapa de EcoHubs</h3>

        </div>

        <div
          ref="mapaElemento"
          class="mapa"
        ></div>

        <div class="mapa-legenda">

          <span class="legenda-ponto"></span>

          Pontos de descarte

        </div>

      </div>

    </div>

    <!-- Aviso acadêmico -->
    <div class="aviso">

      <Info :size="19" />

      <p>
        Protótipo acadêmico. Os endereços utilizam
        ecopontos públicos como referência.
        Algumas coordenadas são aproximadas.
        As parcerias e a concessão de EcoPoints
        são simuladas. Confirme os horários e
        materiais aceitos antes do descarte.
      </p>

    </div>

  </section>
</template>

<style scoped>
.ecohubs-section {
  max-width: 1280px;
  margin: 0 auto;
  padding: 48px 24px;
  scroll-margin-top: 30px;
}

.eyebrow {
  color: #218653;
  font-size: 12px;
  font-weight: 600;
  letter-spacing: 1.4px;
}

.section-header h2 {
  color: #123d2b;
  font-size: 30px;
  font-weight: 700;
  margin: 6px 0;
}

.section-header p {
  color: #60736a;
  font-size: 14px;
}

/* Pesquisa */

.filtros {
  display: flex;
  gap: 16px;
  margin: 25px 0 18px;
}

.campo-busca {
  display: flex;
  align-items: center;
  gap: 12px;
  flex: 1;
  padding: 14px 16px;
  background: white;
  border: 1px solid #dbe5d6;
  border-radius: 9px;
  color: #218653;
}

.campo-busca:focus-within {
  border-color: #218653;
}

.campo-busca input {
  width: 100%;
  border: none;
  outline: none;
  background: transparent;
  font-size: 14px;
  color: #123d2b;
}

.filtros select {
  padding: 12px 18px;
  border: 1px solid #dbe5d6;
  background: white;
  border-radius: 9px;
  color: #123d2b;
  font-size: 14px;
}

.resultado {
  display: flex;
  align-items: center;
  gap: 8px;
  color: #60736a;
  font-size: 13px;
  margin-bottom: 15px;
}

/* Layout principal */

.ecohubs-layout {
  display: grid;
  grid-template-columns: 1fr 1.3fr;
  gap: 24px;
  align-items: start;
}

/* Lista */

.hubs-lista {
  display: flex;
  flex-direction: column;
  gap: 16px;
  max-height: 650px;
  overflow-y: auto;
  padding-right: 8px;
}

.hubs-lista::-webkit-scrollbar {
  width: 6px;
}

.hubs-lista::-webkit-scrollbar-thumb {
  background: #b8cbb4;
  border-radius: 10px;
}

/* Cards */

.hub-card {
  background: white;
  border: 1px solid #dbe5d6;
  border-radius: 14px;
  padding: 22px;
  transition: 0.2s;
}

.hub-card:hover {
  border-color: #7db88a;
  box-shadow: 0 5px 18px #123d2b09;
}

.hub-header {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 20px;
}

.hub-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 48px;
  height: 48px;
  flex-shrink: 0;
  background: #e3eedc;
  border-radius: 11px;
  color: #218653;
}

.hub-header h3 {
  color: #123d2b;
  font-size: 17px;
  font-weight: 700;
  margin: 0;
}

.hub-header span {
  font-size: 12px;
  color: #60736a;
}

/* Informações */

.hub-info {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  color: #218653;
  margin-bottom: 15px;
}

.hub-info svg {
  flex-shrink: 0;
}

.hub-info p {
  color: #60736a;
  font-size: 13px;
  line-height: 1.6;
  margin: 0;
}

.endereco {
  display: flex;
  flex-direction: column;
  gap: 3px;
}

.endereco strong {
  color: #123d2b;
  font-size: 14px;
}

/* Materiais */

.materiais {
  margin: 18px 0;
}

.materiais strong {
  font-size: 12px;
  color: #123d2b;
}

.tags {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-top: 8px;
}

.tags span {
  padding: 5px 9px;
  background: #e3eedc;
  border-radius: 5px;
  color: #218653;
  font-size: 11px;
  font-weight: 600;
}

/* Localização aproximada */

.aviso-localizacao {
  display: flex;
  align-items: center;
  gap: 6px;
  color: #a66a19;
  background: #faf3e5;
  padding: 8px 10px;
  border-radius: 6px;
  font-size: 11px;
  margin-bottom: 14px;
}

/* Botões */

.hub-acoes {
  display: flex;
  gap: 10px;
}

.hub-acoes button {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 7px;
  flex: 1;
  padding: 12px 8px;
  border-radius: 7px;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: 0.2s;
}

.btn-localizar {
  background: white;
  border: 1px solid #123d2b;
  color: #123d2b;
}

.btn-localizar:hover {
  background: #e3eedc;
}

.btn-rota {
  background: #123d2b;
  border: 1px solid #123d2b;
  color: white;
}

.btn-rota:hover {
  background: #218653;
}

/* Mapa */

.mapa-container {
  background: white;
  border: 1px solid #dbe5d6;
  border-radius: 14px;
  overflow: hidden;
  position: sticky;
  top: 20px;
}

.mapa-header {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 18px;
  color: #218653;
}

.mapa-header h3 {
  font-size: 17px;
  color: #123d2b;
  font-weight: 700;
  margin: 0;
}

.mapa {
  width: 100%;
  height: 540px;
  z-index: 1;
}

.mapa-legenda {
  display: flex;
  align-items: center;
  gap: 9px;
  padding: 15px 18px;
  font-size: 12px;
  color: #60736a;
}

.legenda-ponto {
  width: 12px;
  height: 12px;
  background: #218653;
  border-radius: 50%;
}

/* Aviso acadêmico */

.aviso {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  background: #e3eedc;
  color: #476553;
  padding: 16px;
  font-size: 12px;
  border-radius: 8px;
  margin-top: 24px;
}

.aviso svg {
  flex-shrink: 0;
}

.aviso p {
  margin: 0;
}

/* Sem resultados */

.sem-resultados {
  padding: 40px 16px;
  background: white;
  text-align: center;
  border-radius: 12px;
  color: #60736a;
}

.sem-resultados h3 {
  margin: 12px 0;
  color: #123d2b;
}

.sem-resultados button {
  background: #123d2b;
  color: white;
  border: none;
  padding: 10px 18px;
  border-radius: 7px;
  margin-top: 15px;
  cursor: pointer;
}

/* Responsividade */

@media (max-width: 800px) {
  .ecohubs-layout {
    grid-template-columns: 1fr;
  }

  .filtros {
    flex-direction: column;
  }

  .mapa {
    height: 350px;
  }

  .mapa-container {
    position: static;
  }

  .hubs-lista {
    max-height: 500px;
  }
}
</style>
