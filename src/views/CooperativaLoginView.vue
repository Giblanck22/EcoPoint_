
<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { Recycle, LockKeyhole, Mail } from 'lucide-vue-next'

const router = useRouter()

const email = ref('')
const senha = ref('')
const erro = ref('')

function entrar() {
  erro.value = ''

  // Acesso demonstrativo para desenvolvimento acadêmico
  if (email.value === 'cooperativa@ecopoint.com' && senha.value === '123456') {
    localStorage.setItem('ecopoint_cooperativa', 'true')
    router.push('/cooperativa/dashboard')
  } else {
    erro.value = 'E-mail ou senha incorretos.'
  }
}
</script>

<template>
  <main class="coop-login">
    <section class="coop-banner">
      <div class="brand"><Recycle /> EcoPoint</div>

      <div class="banner-content">
        <div class="recycle-circle"><Recycle /></div>
        <small>GESTÃO SUSTENTÁVEL</small>
        <h1>Juntos por um futuro mais sustentável.</h1>
        <p>Gerencie entregas, materiais e o impacto da sua cooperativa.</p>
      </div>

      <footer>EcoPoint — Projeto acadêmico</footer>
    </section>

    <section class="coop-form-area">
      <form class="coop-form" @submit.prevent="entrar">
        <div class="lock-icon"><LockKeyhole /></div>
        <small>ÁREA ADMINISTRATIVA</small>
        <h2>Acesso da cooperativa</h2>
        <p>Entre para gerenciar sua unidade.</p>

        <label>E-mail</label>
        <div class="field">
          <Mail />
          <input v-model="email" type="email" placeholder="cooperativa@ecopoint.com" required />
        </div>

        <label>Senha</label>
        <div class="field">
          <LockKeyhole />
          <input v-model="senha" type="password" placeholder="Digite sua senha" required />
        </div>

        <p v-if="erro" class="error">{{ erro }}</p>

        <button type="submit">Entrar no painel →</button>

        <a href="/login">Voltar ao acesso do usuário</a>

        <div class="demo">
          <strong>Acesso demonstrativo</strong>
          <p>E-mail: cooperativa@ecopoint.com</p>
          <p>Senha: 123456</p>
        </div>
      </form>
    </section>
  </main>
</template>

<style scoped>
.coop-login {
  min-height: 100vh;
  display: grid;
  grid-template-columns: 1fr 1fr;
  background: #f3f7ef;
  color: #103e2d;
  font-family: inherit;
}
.coop-banner {
  background: linear-gradient(145deg, #124632, #205d43);
  color: white;
  padding: 30px 5%;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.brand {
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 23px;
  font-weight: 800;
}
.brand svg { color: #c1e85c; }
.banner-content { max-width: 450px; }
.recycle-circle {
  width: 140px;
  height: 140px;
  border: 1px solid #ffffff35;
  border-radius: 50%;
  display: grid;
  place-items: center;
  margin-bottom: 30px;
  color: #c1e85c;
}
.recycle-circle svg { width: 65px; height: 65px; }
.banner-content small, .coop-form > small {
  color: #80b84b;
  font-weight: 800;
  letter-spacing: 2px;
}
.banner-content h1 { font-size: 34px; margin: 15px 0; }
.banner-content p { line-height: 1.7; }
.coop-banner footer { font-size: 12px; color: #c6ddce; }
.coop-form-area {
  display: grid;
  place-items: center;
  padding: 35px 20px;
}
.coop-form { width: 100%; max-width: 380px; }
.lock-icon {
  background: #e1edda;
  width: 42px;
  height: 42px;
  display: grid;
  place-items: center;
  border-radius: 12px;
  margin-bottom: 20px;
  color: #16844e;
}
.coop-form h2 { font-size: 26px; margin: 10px 0 5px; }
.coop-form > p { font-size: 13px; color: #617267; margin-bottom: 28px; }
.coop-form label { display: block; font-size: 13px; font-weight: 600; margin: 16px 0 7px; }
.field {
  display: flex;
  align-items: center;
  gap: 10px;
  background: white;
  border: 1px solid #d6e2d2;
  border-radius: 7px;
  padding: 0 12px;
  height: 45px;
}
.field svg { width: 17px; color: #16844e; }
.field input { border: 0; outline: 0; width: 100%; background: transparent; }
.coop-form button {
  width: 100%;
  border: 0;
  background: #124632;
  color: white;
  padding: 14px;
  border-radius: 7px;
  margin: 20px 0 15px;
  cursor: pointer;
  font-weight: 700;
}
.coop-form > a { display: block; text-align: center; font-size: 12px; color: #16844e; }
.demo { background: #e4eedc; border: 1px solid #d0dfc7; padding: 14px; border-radius: 8px; margin-top: 24px; font-size: 12px; }
.demo p { margin: 6px 0 0; }
.error { color: #bd3333 !important; margin: 10px 0 !important; }
@media(max-width: 750px) {
  .coop-login { grid-template-columns: 1fr; }
  .coop-banner { min-height: 300px; }
  .banner-content { margin: 35px 0; }
  .recycle-circle { width: 80px; height: 80px; }
  .recycle-circle svg { width: 40px; }
  .banner-content h1 { font-size: 26px; }
}
</style>
