import { ref } from 'vue'

const API_URL = (
  import.meta.env.VITE_API_URL ||
  'http://127.0.0.1:8000'
).replace(/\/+$/, '')

// Recupera a sessão salva
function carregarSessao() {
  try {
    const sessao = JSON.parse(
      sessionStorage.getItem('ecopoint_sessao')
    )

    return sessao?.usuario && sessao?.token
      ? sessao
      : null
  } catch {
    return null
  }
}

const sessaoInicial = carregarSessao()

export const usuarioAtual = ref(
  sessaoInicial?.usuario || null
)

export const tokenAtual = ref(
  sessaoInicial?.token || null
)

// Comunicação com a API
export async function api(caminho, opcoes = {}) {
  let resposta

  try {
    resposta = await fetch(`${API_URL}${caminho}`, {
      ...opcoes,
      headers: {
        'Content-Type': 'application/json',
        ...opcoes.headers,
      },
    })
  } catch {
    throw new Error(
      'Não foi possível conectar ao servidor. Verifique se o back-end está rodando.'
    )
  }

  if (resposta.status === 204) {
    return null
  }

  const dados = await resposta.json().catch(() => null)

  if (!resposta.ok) {
    throw new Error(
      typeof dados?.detail === 'string'
        ? dados.detail
        : 'Não foi possível concluir a operação.'
    )
  }

  return dados
}

// Salva a sessão autenticada
function iniciarSessao(dados) {
  usuarioAtual.value = dados.usuario
  tokenAtual.value = dados.token

  sessionStorage.setItem(
    'ecopoint_sessao',
    JSON.stringify({
      usuario: dados.usuario,
      token: dados.token,
    })
  )

  return dados.usuario
}

// Login real
export async function login(
  email,
  senha,
  tipoEsperado = 'usuario'
) {
  const dados = await api('/auth/login', {
    method: 'POST',
    body: JSON.stringify({
      email: email.trim().toLowerCase(),
      senha,
    }),
  })

  if (dados.usuario.tipo !== tipoEsperado) {
    throw new Error(
      'Esta conta não possui acesso a esta área.'
    )
  }

  return iniciarSessao(dados)
}

// Cadastro real
export async function cadastrar(nome, email, senha) {
  await api('/auth/cadastro', {
    method: 'POST',
    body: JSON.stringify({
      nome: nome.trim(),
      email: email.trim().toLowerCase(),
      senha,
    }),
  })

  // Autentica após criar a conta
  return await login(email, senha)
}

// Requisições protegidas por token
export async function apiAutenticada(
  caminho,
  opcoes = {}
) {
  if (!tokenAtual.value) {
    throw new Error('Faça login para continuar.')
  }

  return api(caminho, {
    ...opcoes,
    headers: {
      ...opcoes.headers,
      Authorization: `Bearer ${tokenAtual.value}`,
    },
  })
}

// Consulta os dados do usuário autenticado
export async function consultarUsuario() {
  const usuario = await apiAutenticada('/auth/me')

  usuarioAtual.value = usuario

  sessionStorage.setItem(
    'ecopoint_sessao',
    JSON.stringify({
      usuario,
      token: tokenAtual.value,
    })
  )

  return usuario
}

// Encerra a sessão
export function logout() {
  usuarioAtual.value = null
  tokenAtual.value = null

  sessionStorage.removeItem('ecopoint_sessao')
  localStorage.removeItem('ecopoint_cooperativa')
}

// Verifica se existe uma sessão
export function estaAutenticado() {
  return Boolean(
    usuarioAtual.value && tokenAtual.value
  )
}

// Verifica o perfil da cooperativa
export function estaAutenticadoComoCooperativa() {
  return (
    estaAutenticado() &&
    usuarioAtual.value.tipo === 'cooperativa'
  )
}
