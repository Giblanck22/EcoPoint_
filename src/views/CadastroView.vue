<script setup>
import { ref } from 'vue'

import {
  useRouter,
  RouterLink,
} from 'vue-router'

import {
  Recycle,
  UserRound,
  UserPlus,
  Mail,
  LockKeyhole,
  Eye,
  EyeOff,
  ArrowRight,
  Leaf,
  Gift,
  CheckCircle,
  LoaderCircle,
} from 'lucide-vue-next'

import { cadastrar } from '../services/auth.js'

const router = useRouter()

const nome = ref('')
const email = ref('')
const senha = ref('')
const confirmarSenha = ref('')

const mostrarSenha = ref(false)
const mostrarConfirmacao = ref(false)

const erro = ref('')
const carregando = ref(false)

async function criarConta() {
  if (carregando.value) return

  erro.value = ''

  if (senha.value !== confirmarSenha.value) {
    erro.value = 'As senhas não coincidem.'
    return
  }

  carregando.value = true

  try {
    await cadastrar(
      nome.value,
      email.value,
      senha.value
    )

    await router.replace('/inicio')
  } catch (error) {
    erro.value = error.message
  } finally {
    carregando.value = false
  }
}
</script>

<template>
  <main class="auth-page">
    <section class="auth-painel">
      <div class="auth-logo">
        <Recycle :size="38" />
        <span>Eco<strong>Point</strong></span>
      </div>

      <div class="auth-apresentacao">
        <div class="auth-ilustracao">
          <Leaf :size="115" :stroke-width="1.5" />
        </div>

        <span class="auth-tag">
          FAÇA PARTE DA MUDANÇA
        </span>

        <h1>
          Pequenas atitudes.
          Grandes transformações.
        </h1>

        <p>
          Comece sua jornada sustentável
          e transforme materiais recicláveis
          em novas oportunidades.
        </p>

        <div class="auth-beneficios">
          <div>
            <Leaf :size="22" />
            Contribua com o meio ambiente
          </div>

          <div>
            <CheckCircle :size="22" />
            Acompanhe seu impacto
          </div>

          <div>
            <Gift :size="22" />
            Ganhe descontos nas suas compras
          </div>
        </div>
      </div>

      <small>EcoPoint — Projeto acadêmico</small>
    </section>

    <section class="auth-area">
      <div class="auth-form-container">
        <div class="auth-icone">
          <UserPlus :size="28" />
        </div>

        <span class="auth-subtitulo">
          FAÇA PARTE DO ECOPOINT
        </span>

        <h2>Crie sua conta</h2>

        <p class="auth-descricao">
          Preencha seus dados para começar.
        </p>

        <form
          class="auth-form"
          @submit.prevent="criarConta"
        >
          <label for="nome">Nome completo</label>

          <div class="auth-campo">
            <UserRound :size="19" />

            <input
              id="nome"
              v-model="nome"
              type="text"
              placeholder="Seu nome completo"
              autocomplete="name"
              minlength="3"
              :disabled="carregando"
              required
            />
          </div>

          <label for="email">E-mail</label>

          <div class="auth-campo">
            <Mail :size="19" />

            <input
              id="email"
              v-model="email"
              type="email"
              placeholder="seu@email.com"
              autocomplete="email"
              :disabled="carregando"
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
              placeholder="Crie uma senha"
              autocomplete="new-password"
              minlength="6"
              :disabled="carregando"
              required
            />

            <button
              type="button"
              class="auth-eye"
              :aria-label="
                mostrarSenha
                  ? 'Ocultar senha'
                  : 'Mostrar senha'
              "
              @click="mostrarSenha = !mostrarSenha"
            >
              <EyeOff v-if="mostrarSenha" :size="19" />
              <Eye v-else :size="19" />
            </button>
          </div>

          <small class="auth-ajuda">
            Utilize pelo menos 6 caracteres.
          </small>

          <label for="confirmar-senha">
            Confirmar senha
          </label>

          <div class="auth-campo">
            <LockKeyhole :size="19" />

            <input
              id="confirmar-senha"
              v-model="confirmarSenha"
              :type="
                mostrarConfirmacao
                  ? 'text'
                  : 'password'
              "
              placeholder="Repita sua senha"
              autocomplete="new-password"
              :disabled="carregando"
              required
            />

            <button
              type="button"
              class="auth-eye"
              :aria-label="
                mostrarConfirmacao
                  ? 'Ocultar confirmação'
                  : 'Mostrar confirmação'
              "
              @click="
                mostrarConfirmacao = !mostrarConfirmacao
              "
            >
              <EyeOff
                v-if="mostrarConfirmacao"
                :size="19"
              />

              <Eye v-else :size="19" />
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
            :disabled="carregando"
          >
            {{
              carregando
                ? 'Criando conta...'
                : 'Criar minha conta'
            }}

            <LoaderCircle
              v-if="carregando"
              :size="19"
              class="carregando"
            />

            <ArrowRight v-else :size="19" />
          </button>
        </form>

        <div class="auth-redirecionar">
          Já possui uma conta?

          <RouterLink to="/login">
            Faça login
          </RouterLink>
        </div>

        <p class="auth-ajuda">
          Ambiente demonstrativo. Não utilize
          dados pessoais ou senhas reais.
        </p>
      </div>
    </section>
  </main>
</template>

<style src="../assets/auth.css"></style>

<style scoped>
.auth-botao:disabled {
  opacity: 0.65;
  cursor: wait;
}

.carregando {
  animation: girar 1s linear infinite;
}

@keyframes girar {
  to {
    transform: rotate(360deg);
  }
}
</style>
