
<script setup>
import { ref } from 'vue'

import {
  useRouter,
  RouterLink
} from 'vue-router'

import {
  Recycle,
  Mail,
  LockKeyhole,
  Eye,
  EyeOff,
  ArrowRight,
  Leaf,
  Gift,
  CheckCircle
} from 'lucide-vue-next'

import { login } from '../services/auth.js'

const router = useRouter()

const email = ref('')
const senha = ref('')
const mostrarSenha = ref(false)
const erro = ref('')

function entrar() {
  erro.value = ''

  try {
    login(email.value, senha.value)

    router.push('/inicio')
  } catch (error) {
    erro.value = error.message
  }
}

function preencherDemo() {
  email.value = 'demo@ecopoint.com'
  senha.value = 'eco123'
  erro.value = ''
}
</script>

<template>
  <main class="auth-page">

    <!-- Painel esquerdo -->
    <section class="auth-painel">

      <div class="auth-logo">
        <Recycle :size="38" />
        <span>Eco<strong>Point</strong></span>
      </div>

      <div class="auth-apresentacao">

        <div class="auth-ilustracao">
          <Recycle :size="115" :stroke-width="1.5" />
        </div>

        <span class="auth-tag">
          UM FUTURO MAIS SUSTENTÁVEL
        </span>

        <h1>
          Transforme suas atitudes
          em recompensas.
        </h1>

        <p>
          Recicle seus materiais, acumule EcoPoints
          e ganhe descontos nas suas compras.
        </p>

        <div class="auth-beneficios">

          <div>
            <Leaf :size="22" />
            Recicle de forma consciente
          </div>

          <div>
            <CheckCircle :size="22" />
            Acumule EcoPoints
          </div>

          <div>
            <Gift :size="22" />
            Resgate descontos
          </div>

        </div>

      </div>

      <small>EcoPoint — Projeto acadêmico</small>

    </section>

    <!-- Formulário -->
    <section class="auth-area">

      <div class="auth-form-container">

        <div class="auth-icone">
          <LockKeyhole :size="27" />
        </div>

        <span class="auth-subtitulo">
          MINHA CONTA
        </span>

        <h2>Bem-vindo de volta!</h2>

        <p class="auth-descricao">
          Acesse sua conta e acompanhe seus EcoPoints.
        </p>

        <form
          class="auth-form"
          @submit.prevent="entrar"
        >

          <label for="email">E-mail</label>

          <div class="auth-campo">

            <Mail :size="19" />

            <input
              id="email"
              v-model="email"
              type="email"
              placeholder="seu@email.com"
              autocomplete="email"
              required
            />

          </div>

          <label for="senha">Senha</label>

          <div class="auth-campo">

            <LockKeyhole :size="19" />

            <input
              id="senha"
              v-model="senha"
              :type="mostrarSenha ? 'text' : 'password'"
              placeholder="Digite sua senha"
              autocomplete="current-password"
              required
            />

            <button
              type="button"
              class="auth-eye"
              :aria-label="mostrarSenha
                ? 'Ocultar senha'
                : 'Mostrar senha'"
              @click="mostrarSenha = !mostrarSenha"
            >

              <EyeOff
                v-if="mostrarSenha"
                :size="20"
              />

              <Eye
                v-else
                :size="20"
              />

            </button>

          </div>

          <div
            v-if="erro"
            class="auth-erro"
            role="alert"
          >
            {{ erro }}
          </div>

          <button
            type="submit"
            class="auth-botao"
          >
            Entrar na minha conta
            <ArrowRight :size="19" />
          </button>

        </form>

        <div class="auth-redirecionar">

          Não tem uma conta?

          <RouterLink to="/cadastro">
            Cadastre-se
          </RouterLink>

        </div>

        <div class="auth-demo">

          <strong>Conheça o EcoPoint</strong>

          <p>
            Utilize nossa conta demonstrativa
            para testar a plataforma.
          </p>

          <button
            type="button"
            @click="preencherDemo"
          >
            Preencher acesso de demonstração
          </button>

        </div>

      </div>

    </section>

  </main>
</template>

<style src="../assets/auth.css"></style>
