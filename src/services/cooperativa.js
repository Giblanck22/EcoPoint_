import { apiAutenticada } from './auth.js'

export function listarEntregasCooperativa() {
  return apiAutenticada('/cooperativa/entregas')
}

export function cadastrarEntregaCooperativa(dados) {
  return apiAutenticada('/cooperativa/entregas', {
    method: 'POST', body: JSON.stringify(dados)
  })
}

export function confirmarEntregaCooperativa(id, peso) {
  return apiAutenticada(`/cooperativa/entregas/${id}/confirmar`, {
    method: 'PATCH', body: JSON.stringify({ peso_confirmado: Number(peso) })
  })
}

export function listarMateriaisCooperativa() {
  return apiAutenticada('/materiais')
}

export function cadastrarMaterialCooperativa(nome) {
  return apiAutenticada('/cooperativa/materiais', {
    method: 'POST', body: JSON.stringify({ nome, pontos: 20 })
  })
}

export function editarMaterialCooperativa(id, nome, pontos = 20) {
  return apiAutenticada(`/cooperativa/materiais/${id}`, {
    method: 'PATCH', body: JSON.stringify({ nome })
  })
}

export function excluirMaterialCooperativa(id) {
  return apiAutenticada(`/cooperativa/materiais/${id}`, { method: 'DELETE' })
}
