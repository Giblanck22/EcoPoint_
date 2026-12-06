<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { Recycle, LockKeyhole, Mail } from 'lucide-vue-next'
import { login } from '../services/auth.js'
const router = useRouter()
const email = ref('')
const senha = ref('')
const erro = ref('')
const carregando = ref(false)
async function entrar() {
  if (carregando.value) return
  erro.value = ''
  carregando.value = true
  try {
    await login(email.value, senha.value, 'cooperativa')
    await router.replace('/cooperativa/dashboard')
  } catch (error) { erro.value = error.message }
  finally { carregando.value = false }
}
</script>
<template>
  <main class="pagina">
    <section class="painel">
      <div class="marca"><Recycle /> EcoPoint</div>
      <h1>Área da cooperativa</h1>
      <p>Acesse o painel administrativo.</p>
      <form @submit.prevent="entrar">
        <label for="email"><Mail :size="18" /> E-mail</label>
        <input id="email" v-model="email" type="email" autocomplete="username" required />
        <label for="senha"><LockKeyhole :size="18" /> Senha</label>
        <input id="senha" v-model="senha" type="password" autocomplete="current-password" required />
        <p v-if="erro" class="erro" role="alert">{{ erro }}</p>
        <button :disabled="carregando" type="submit">{{ carregando ? 'Entrando...' : 'Entrar' }}</button>
      </form>
      <RouterLink to="/login">Voltar para a área do usuário</RouterLink>
    </section>
  </main>
</template>
<style scoped>
.pagina { min-height: 100vh; display: grid; place-items: center; background: #edf5e8; padding: 24px; color: #123d2b; }
.painel { width: min(100%, 440px); background: white; padding: 36px; border-radius: 18px; box-shadow: 0 12px 40px #123d2b18; }
.marca { display: flex; align-items: center; gap: 10px; font-size: 28px; font-weight: 700; margin-bottom: 24px; }
h1 { font-size: 26px; margin-bottom: 8px; }
p { color: #627267; }
form { display: grid; gap: 12px; margin: 24px 0; }
label { display: flex; align-items: center; gap: 8px; font-weight: 600; }
input { width: 100%; padding: 12px; border: 1px solid #dce5d9; border-radius: 8px; font: inherit; }
button { padding: 14px; background: #123d2b; color: white; border: 0; border-radius: 8px; cursor: pointer; font-weight: 600; }
button:disabled { opacity: .6; cursor: wait; }
.erro { color: #b42318; }
a { color: #238b57; }
</style>
