import { reactive } from 'vue'
import { buscarRecompensas } from '../services/usuario.js'

// Lista reativa de recompensas
export const recompensas = reactive([])

// Busca as recompensas cadastradas no banco
export async function carregarRecompensas() {
  const dados = await buscarRecompensas()

  const lista = dados.map(recompensa => ({
    id: recompensa.id,
    valor: Number(recompensa.valor),
    pontos: Number(recompensa.pontos),
    parceiro:
      recompensa.parceiro || 'Supermercado parceiro'
  }))

  recompensas.splice(
    0,
    recompensas.length,
    ...lista
  )

  return recompensas
}
