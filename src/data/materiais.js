import { reactive } from 'vue'
import { buscarMateriais } from '../services/usuario.js'

// Configurações visuais dos materiais
const estilos = {
  papel: {
    icone: 'Newspaper',
    cor: '#3979be'
  },

  vidro: {
    icone: 'Wine',
    cor: '#238b57'
  },

  plastico: {
    icone: 'Milk',
    cor: '#d45648'
  },

  metais: {
    icone: 'Cog',
    cor: '#ad872e'
  },

  metal: {
    icone: 'Cog',
    cor: '#ad872e'
  },

  aluminio: {
    icone: 'Cylinder',
    cor: '#677b84'
  }
}

// Lista reativa de materiais
export const materiais = reactive([])

// Padroniza os nomes dos materiais
function normalizar(nome) {
  return String(nome)
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase()
    .trim()
}

// Busca os materiais cadastrados no banco
export async function carregarMateriais() {
  const dados = await buscarMateriais()

  const lista = dados.map(material => {
    const estilo = estilos[normalizar(material.nome)] || {
      icone: 'Cylinder',
      cor: '#238b57'
    }

    return {
      id: material.id,
      nome: material.nome,
      pontos: Number(material.pontos),
      icone: estilo.icone,
      cor: estilo.cor
    }
  })

  materiais.splice(0, materiais.length, ...lista)

  return materiais
}
