
import { ref } from 'vue'

function carregarSessao() {
  try {
    return JSON.parse(
      sessionStorage.getItem('ecopoint_sessao')
    )
  } catch {
    return null
  }
}

export const usuarioAtual = ref(carregarSessao())

const contas = [
  {
    id: 'demo',
    nome: 'Reciclador',
    email: 'demo@ecopoint.com',
    senha: 'eco123',
    tipo: 'usuario'
  }
]

// Cria uma sessão simulada
function iniciarSessao(conta) {
  const usuario = {
    id: conta.id,
    nome: conta.nome,
    email: conta.email,
    tipo: conta.tipo
  }

  usuarioAtual.value = usuario

  sessionStorage.setItem(
    'ecopoint_sessao',
    JSON.stringify(usuario)
  )

  return usuario
}

// Login
export function login(email, senha) {
  const conta = contas.find(
    item =>
      item.email === email.trim().toLowerCase() &&
      item.senha === senha
  )

  if (!conta) {
    throw new Error('E-mail ou senha incorretos.')
  }

  return iniciarSessao(conta)
}

// Cadastro
export function cadastrar(nome, email, senha) {
  nome = nome.trim()
  email = email.trim().toLowerCase()

  if (nome.length < 3) {
    throw new Error('Informe seu nome completo.')
  }

  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
    throw new Error('Informe um e-mail válido.')
  }

  if (senha.length < 6) {
    throw new Error(
      'A senha deve possuir pelo menos 6 caracteres.'
    )
  }

  const existe = contas.some(
    item => item.email === email
  )

  if (existe) {
    throw new Error('Este e-mail já está cadastrado.')
  }

  const novaConta = {
    id: crypto.randomUUID(),
    nome,
    email,
    senha,
    tipo: 'usuario'
  }

  contas.push(novaConta)

  return iniciarSessao(novaConta)
}

// Encerra a sessão
export function logout() {
  usuarioAtual.value = null

  sessionStorage.removeItem('ecopoint_sessao')
}

// Verifica se existe uma sessão
export function estaAutenticado() {
  return usuarioAtual.value !== null
}
