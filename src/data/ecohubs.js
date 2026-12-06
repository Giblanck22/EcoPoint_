import { reactive } from 'vue'
import { buscarEcoHubs } from '../services/usuario.js'

export const ecohubs = reactive([])

function converterCoordenada(valor) {
  if (valor === null || valor === undefined || valor === '') {
    return null
  }

  const numero = Number(valor)

  return Number.isFinite(numero) ? numero : null
}

export async function carregarEcoHubs() {
  const dados = await buscarEcoHubs()

  if (!Array.isArray(dados)) {
    throw new Error('Resposta inválida ao consultar os EcoHubs.')
  }

  const lista = dados.map(hub => ({
    id: hub.id,
    nome: hub.nome,
    endereco: hub.endereco,
    bairro: hub.bairro,
    cidade: hub.cidade,
    estado: hub.estado,
    cep: hub.cep || '',
    horario: hub.horario || 'Consultar unidade',

    materiais: Array.isArray(hub.materiais)
      ? hub.materiais
      : [],

    latitude: converterCoordenada(hub.latitude),
    longitude: converterCoordenada(hub.longitude),

    localizacaoAproximada:
      hub.localizacao_aproximada ?? true
  }))

  ecohubs.splice(0, ecohubs.length, ...lista)

  return ecohubs
}
