import { apiAutenticada } from './auth.js'

export function listarEntregasCooperativa() {
  return apiAutenticada('/cooperativa/entregas')
}

export function cadastrarEntregaCooperativa(dados) {
  return apiAutenticada('/cooperativa/entregas', {
    method: 'POST',
    body: JSON.stringify(dados)
  })
}

export function confirmarEntregaCooperativa(id, peso) {
  return apiAutenticada(
    `/cooperativa/entregas/${id}/confirmar`,
    {
      method: 'PATCH',
      body: JSON.stringify({
        peso_confirmado: Number(peso)
      })
    }
  )
}

export function listarMateriaisCooperativa() {
  return apiAutenticada('/materiais')
}

export function cadastrarMaterialCooperativa(nome, pontos = 20) {
  return apiAutenticada('/cooperativa/materiais', {
    method: 'POST',
    body: JSON.stringify({
      nome: nome.trim(),
      pontos: Number(pontos)
    })
  })
}

export function editarMaterialCooperativa(id, nome, pontos) {
  return apiAutenticada(
    `/cooperativa/materiais/${id}`,
    {
      method: 'PATCH',
      body: JSON.stringify({
        nome: nome.trim(),
        pontos: Number(pontos)
      })
    }
  )
}

export function excluirMaterialCooperativa(id) {
  return apiAutenticada(
    `/cooperativa/materiais/${id}`,
    {
      method: 'DELETE'
    }
  )
}
