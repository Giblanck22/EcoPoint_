import { api, apiAutenticada } from './auth.js'

// Consultar saldo do usuário
export async function buscarSaldo() {
  const dados = await apiAutenticada('/saldo')

  return dados.saldo
}

// Consultar histórico de movimentações
export async function buscarMovimentacoes() {
  return apiAutenticada('/movimentacoes')
}

// Consultar materiais recicláveis
export async function buscarMateriais() {
  return api('/materiais')
}

// Consultar recompensas disponíveis
export async function buscarRecompensas() {
  return api('/recompensas')
}

// Consultar pontos de coleta
export async function buscarEcoHubs() {
  return api('/ecohubs')
}

// Realizar resgate de recompensa
export async function resgatarRecompensa(recompensaId) {
  return apiAutenticada('/resgates', {
    method: 'POST',
    body: JSON.stringify({
      recompensa_id: recompensaId,
    }),
  })
}

// Carregar saldo e extrato simultaneamente
export async function buscarDadosUsuario() {
  const [saldo, movimentacoes] = await Promise.all([
    buscarSaldo(),
    buscarMovimentacoes(),
  ])

  return {
    saldo,
    movimentacoes,
  }
}
