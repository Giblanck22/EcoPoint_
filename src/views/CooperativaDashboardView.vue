

<script setup>
import { ref, computed, watch } from 'vue'
import { useRouter } from 'vue-router'
import {
  Recycle, LayoutDashboard, PackagePlus, Scale,
  History, Boxes, LogOut, Leaf, Weight, Truck
} from 'lucide-vue-next'

import ConfirmarPeso from '../components/ConfirmarPeso.vue'
import HistoricoEntregas from '../components/HistoricoEntregas.vue'
import GerenciarMateriais from '../components/GerenciarMateriais.vue'

const router = useRouter()

const menuAtivo = ref('dashboard')

const menu = [
  { id: 'dashboard', nome: 'Dashboard', icon: LayoutDashboard },
  { id: 'entregas', nome: 'Cadastro de entregas', icon: PackagePlus },
  { id: 'peso', nome: 'Confirmar peso', icon: Scale },
  { id: 'historico', nome: 'Histórico de entregas', icon: History },
  { id: 'materiais', nome: 'Materiais', icon: Boxes }
]

const materiaisPadrao = [
  'Papel',
  'Papelão',
  'Plástico',
  'Vidro',
  'Metal',
  'Alumínio',
  'Óleo de cozinha',
  'Eletrônicos'
]

function carregarMateriais() {
  try {
    const salvos = localStorage.getItem('ecopoint_materiais')

    if (salvos) {
      return JSON.parse(salvos)
    }

    return materiaisPadrao.map((nome, index) => ({
      id: index + 1,
      nome
    }))
  } catch {
    return materiaisPadrao.map((nome, index) => ({
      id: index + 1,
      nome
    }))
  }
}

const materiais = ref(carregarMateriais())

const materiaisDisponiveis = computed(() =>
  materiais.value.map(material => material.nome)
)

const novaEntrega = ref({
  cooperado: '',
  material: '',
  peso: '',
  data: new Date().toISOString().slice(0, 10),
  observacoes: ''
})

function carregarEntregas() {
  try {
    return JSON.parse(localStorage.getItem('ecopoint_entregas') || '[]')
  } catch {
    return []
  }
}

const entregas = ref(carregarEntregas())

watch(
  entregas,
  (valor) => {
    localStorage.setItem('ecopoint_entregas', JSON.stringify(valor))
  },
  { deep: true }
)

const totalPeso = computed(() =>
  entregas.value.reduce(
    (total, entrega) =>
      total + Number(entrega.pesoConfirmado ?? entrega.peso ?? 0),
    0
  )
)

const entregasPendentes = computed(() =>
  entregas.value.filter(entrega => entrega.status === 'Pendente').length
)

function cadastrarEntrega() {
  const peso = Number(novaEntrega.value.peso)

  if (
    !novaEntrega.value.cooperado.trim() ||
    !novaEntrega.value.material ||
    !peso ||
    peso <= 0 ||
    !novaEntrega.value.data
  ) {
    alert('Preencha corretamente os campos obrigatórios.')
    return
  }

  entregas.value.unshift({
    id: Date.now(),
    cooperado: novaEntrega.value.cooperado.trim(),
    material: novaEntrega.value.material,
    peso,
    data: novaEntrega.value.data,
    observacoes: novaEntrega.value.observacoes.trim(),
    status: 'Pendente'
  })

  novaEntrega.value = {
    cooperado: '',
    material: '',
    peso: '',
    data: new Date().toISOString().slice(0, 10),
    observacoes: ''
  }

  alert('Entrega cadastrada com sucesso!')
}

function sair() {
  localStorage.removeItem('ecopoint_cooperativa')
  router.push('/cooperativa')
}

function formatarData(data) {
  if (!data) return '-'
  return data.split('-').reverse().join('/')
}

function atualizarDados() {
  entregas.value = carregarEntregas()
  materiais.value = carregarMateriais()
}
</script>

<template>
  <div class="admin">
    <aside class="sidebar">
      <div class="logo"><Recycle /> EcoPoint</div>

      <p class="menu-label">MENU PRINCIPAL</p>

      <nav>
        <button
          v-for="item in menu"
          :key="item.id"
          :class="{ active: menuAtivo === item.id }"
          @click="menuAtivo = item.id; atualizarDados()"
        >
          <component :is="item.icon" />
          {{ item.nome }}
        </button>
      </nav>

      <button class="logout" @click="sair">
        <LogOut /> Sair do sistema
      </button>
    </aside>

    <main class="content">
      <header>
        <div>
          <small>ÁREA DA COOPERATIVA</small>
          <h1>Dashboard administrativo</h1>
          <p>Acompanhe as atividades da sua cooperativa.</p>
        </div>

        <div class="profile">
          <div class="avatar">C</div>
          <span>Cooperativa</span>
        </div>
      </header>

      <!-- DASHBOARD -->
      <section v-if="menuAtivo === 'dashboard'">
        <div class="welcome">
          <div>
            <h2>Bem-vinda à gestão EcoPoint!</h2>
            <p>Gerencie as entregas e acompanhe os resultados.</p>
          </div>
          <Recycle />
        </div>

        <div class="cards">
          <article class="card">
            <div class="card-icon"><Truck /></div>
            <span>Entregas recebidas</span>
            <strong>{{ entregas.length }}</strong>
            <small>Total registrado</small>
          </article>

          <article class="card">
            <div class="card-icon"><Weight /></div>
            <span>Peso coletado</span>
            <strong>{{ totalPeso.toFixed(2) }} kg</strong>
            <small>Materiais recebidos</small>
          </article>

          <article class="card">
            <div class="card-icon"><Scale /></div>
            <span>Pendentes</span>
            <strong>{{ entregasPendentes }}</strong>
            <small>Aguardando confirmação</small>
          </article>

          <article class="card">
            <div class="card-icon"><Leaf /></div>
            <span>Tipos de materiais</span>
            <strong>{{ new Set(entregas.map(e => e.material)).size }}</strong>
            <small>Materiais registrados</small>
          </article>
        </div>

        <section class="activity">
          <h3>Atividades recentes</h3>

          <div v-if="entregas.length === 0" class="empty">
            <Recycle />
            <strong>Nenhuma entrega registrada</strong>
            <p>As entregas aparecerão aqui.</p>
          </div>

          <div v-else class="tabela-scroll">
            <table>
              <thead>
                <tr>
                  <th>Cooperado</th>
                  <th>Material</th>
                  <th>Peso</th>
                  <th>Status</th>
                </tr>
              </thead>

              <tbody>
                <tr v-for="entrega in entregas.slice(0, 5)" :key="entrega.id">
                  <td>{{ entrega.cooperado }}</td>
                  <td>{{ entrega.material }}</td>
                  <td>
                    {{ Number(entrega.pesoConfirmado ?? entrega.peso).toFixed(2) }} kg
                  </td>
                  <td>
                    <span :class="entrega.status === 'Confirmada' ? 'status-confirmada' : 'status-pendente'">
                      {{ entrega.status }}
                    </span>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </section>
      </section>

      <!-- CADASTRO DE ENTREGAS -->
      <section v-else-if="menuAtivo === 'entregas'" class="entregas-area">
        <div class="page-title">
          <h2>Cadastro de entregas</h2>
          <p>Registre os materiais recebidos pela cooperativa.</p>
        </div>

        <form class="form-entrega" @submit.prevent="cadastrarEntrega">
          <h3>Nova entrega</h3>

          <div class="form-grid">
            <div class="form-group">
              <label>Nome do cooperado *</label>
              <input
                v-model="novaEntrega.cooperado"
                placeholder="Nome completo"
                required
              />
            </div>

            <div class="form-group">
              <label>Material recebido *</label>
              <select v-model="novaEntrega.material" required>
                <option value="" disabled>Selecione o material</option>
                <option
                  v-for="material in materiaisDisponiveis"
                  :key="material"
                  :value="material"
                >
                  {{ material }}
                </option>
              </select>
            </div>

            <div class="form-group">
              <label>Peso recebido (kg) *</label>
              <input
                v-model="novaEntrega.peso"
                type="number"
                min="0.01"
                step="0.01"
                placeholder="Ex.: 15.50"
                required
              />
            </div>

            <div class="form-group">
              <label>Data da entrega *</label>
              <input v-model="novaEntrega.data" type="date" required />
            </div>

            <div class="form-group full">
              <label>Observações</label>
              <textarea
                v-model="novaEntrega.observacoes"
                rows="3"
                placeholder="Informações adicionais..."
              ></textarea>
            </div>
          </div>

          <button type="submit" class="btn-salvar">
            + Cadastrar entrega
          </button>
        </form>

        <div class="lista-entregas">
          <div class="lista-header">
            <h3>Entregas cadastradas</h3>
            <span>{{ entregas.length }} registro(s)</span>
          </div>

          <div v-if="entregas.length === 0" class="empty">
            <Recycle />
            <strong>Nenhuma entrega cadastrada</strong>
            <p>Os registros aparecerão aqui.</p>
          </div>

          <div v-else class="tabela-scroll">
            <table>
              <thead>
                <tr>
                  <th>Cooperado</th>
                  <th>Material</th>
                  <th>Peso</th>
                  <th>Data</th>
                  <th>Status</th>
                </tr>
              </thead>

              <tbody>
                <tr v-for="entrega in entregas" :key="entrega.id">
                  <td>{{ entrega.cooperado }}</td>
                  <td>{{ entrega.material }}</td>
                  <td>
                    {{ Number(entrega.pesoConfirmado ?? entrega.peso).toFixed(2) }} kg
                  </td>
                  <td>{{ formatarData(entrega.data) }}</td>
                  <td>
                    <span :class="entrega.status === 'Confirmada' ? 'status-confirmada' : 'status-pendente'">
                      {{ entrega.status }}
                    </span>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </section>

      <!-- CONFIRMAÇÃO DE PESO -->
      <section v-else-if="menuAtivo === 'peso'">
        <ConfirmarPeso />
      </section>

      <!-- HISTÓRICO DE ENTREGAS -->
      <section v-else-if="menuAtivo === 'historico'">
        <HistoricoEntregas />
      </section>

      <!-- GERENCIAMENTO DE MATERIAIS -->
      <section v-else-if="menuAtivo === 'materiais'">
        <GerenciarMateriais />
      </section>
    </main>
  </div>
</template>

<style scoped>
.admin {
  min-height: 100vh;
  display: flex;
  background: #f3f7ef;
  color: #173e2e;
  font-family: inherit;
}

.sidebar {
  width: 250px;
  background: #124632;
  color: white;
  padding: 28px 18px;
  display: flex;
  flex-direction: column;
  flex-shrink: 0;
}

.logo {
  font-size: 23px;
  font-weight: 800;
  display: flex;
  align-items: center;
  gap: 9px;
  margin: 0 0 55px 8px;
}

.logo svg { color: #c1e85c; }

.menu-label {
  color: #a7c8b5;
  font-size: 10px;
  letter-spacing: 1.5px;
  margin: 0 10px 15px;
}

nav { display: grid; gap: 8px; }

nav button, .logout {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 13px 12px;
  color: #d7e8dd;
  background: transparent;
  border: 0;
  border-radius: 7px;
  text-align: left;
  cursor: pointer;
  font-size: 13px;
}

nav button svg, .logout svg { width: 18px; }

nav button.active, nav button:hover {
  background: #286348;
  color: #c1e85c;
}

.logout { margin-top: auto; }

.content {
  flex: 1;
  padding: 38px;
  min-width: 0;
}

header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
}

header small {
  color: #39915d;
  font-weight: 800;
  letter-spacing: 1.5px;
}

header h1 { font-size: 25px; margin: 8px 0; }
header p { font-size: 13px; color: #75867a; }

.profile {
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 13px;
}

.avatar {
  background: #dcebd4;
  color: #17613c;
  border-radius: 50%;
  width: 38px;
  height: 38px;
  display: grid;
  place-items: center;
  font-weight: bold;
}

.welcome {
  background: #dfeeda;
  border: 1px solid #d1e4c8;
  padding: 25px;
  border-radius: 12px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 25px;
}

.welcome h2 { font-size: 19px; margin: 0 0 8px; }
.welcome p { font-size: 13px; margin: 0; color: #617568; }
.welcome > svg { width: 40px; height: 40px; color: #39915d; }

.cards {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 16px;
}

.card {
  background: white;
  padding: 20px;
  border: 1px solid #e2e9de;
  border-radius: 10px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.card-icon {
  background: #e6f0df;
  color: #25804c;
  width: 38px;
  height: 38px;
  display: grid;
  place-items: center;
  border-radius: 9px;
}

.card-icon svg { width: 19px; }
.card span { font-size: 12px; color: #65776b; }
.card strong { font-size: 26px; }
.card small { font-size: 11px; color: #8a998e; }

.activity, .form-entrega, .lista-entregas {
  margin-top: 25px;
  background: white;
  border: 1px solid #e2e9de;
  border-radius: 10px;
  padding: 22px;
}

.activity h3, .form-entrega h3, .lista-entregas h3 {
  font-size: 16px;
  margin: 0 0 22px;
}

.empty {
  min-height: 180px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-direction: column;
  gap: 10px;
  color: #75867a;
  font-size: 13px;
}

.empty svg { color: #70a77a; width: 30px; }
.empty p { margin: 0; }

.entregas-area {
  display: flex;
  flex-direction: column;
  gap: 0;
}

.page-title h2 { font-size: 21px; margin: 0 0 7px; }
.page-title p { color: #75867a; font-size: 13px; }

.form-entrega { margin-top: 22px; }

.form-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 18px;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.form-group label {
  font-size: 12px;
  font-weight: 600;
}

.form-group input, .form-group select, .form-group textarea {
  width: 100%;
  padding: 12px;
  border: 1px solid #dce5d9;
  border-radius: 7px;
  background: white;
  color: #173e2e;
  font: inherit;
  font-size: 13px;
  outline-color: #39915d;
}

.form-group textarea { resize: vertical; }
.form-group.full { grid-column: 1 / -1; }

.btn-salvar {
  margin-top: 22px;
  background: #124632;
  color: white;
  border: none;
  border-radius: 7px;
  padding: 13px 22px;
  cursor: pointer;
  font-weight: 600;
}

.btn-salvar:hover { background: #286348; }

.lista-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.lista-header span { font-size: 12px; color: #75867a; }

.tabela-scroll { overflow-x: auto; }

.tabela-scroll table {
  width: 100%;
  border-collapse: collapse;
  font-size: 13px;
}

.tabela-scroll th, .tabela-scroll td {
  padding: 14px 10px;
  border-bottom: 1px solid #edf0ea;
  text-align: left;
  white-space: nowrap;
}

.tabela-scroll th { color: #75867a; font-weight: 600; }

.status-pendente {
  background: #fff2d5;
  color: #a16a0c;
  padding: 5px 9px;
  border-radius: 20px;
  font-size: 11px;
}

.status-confirmada {
  background: #e6f0df;
  color: #25804c;
  padding: 5px 9px;
  border-radius: 20px;
  font-size: 11px;
}

@media(max-width: 950px) {
  .cards { grid-template-columns: repeat(2, 1fr); }
}

@media(max-width: 650px) {
  .sidebar { width: 65px; padding: 20px 8px; }
  .logo { font-size: 0; margin: 0 0 40px; }
  .menu-label, nav button:not(.active) { font-size: 0; }
  nav button { justify-content: center; }
  nav button svg { flex-shrink: 0; }
  .logout { font-size: 0; justify-content: center; }
  .content { padding: 20px 12px; }
  header { align-items: flex-start; }
  header h1 { font-size: 19px; }
  .profile span { display: none; }
  .cards { grid-template-columns: 1fr 1fr; gap: 8px; }
  .card { padding: 12px; }
  .form-grid { grid-template-columns: 1fr; }
  .form-group.full { grid-column: auto; }
  .form-entrega, .lista-entregas { padding: 15px; }
}
</style>
