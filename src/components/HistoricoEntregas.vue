<script setup>
import { ref, computed, onMounted } from 'vue'
import { History, Search, Recycle } from 'lucide-vue-next'

import {
  listarEntregasCooperativa
} from '../services/cooperativa.js'

const entregas = ref([])
const pesquisa = ref('')
const filtroStatus = ref('Todas')
const carregando = ref(true)
const erro = ref('')

async function carregarEntregas() {
  carregando.value = true
  erro.value = ''

  try {
    entregas.value = await listarEntregasCooperativa()
  } catch (error) {
    erro.value = error.message
  } finally {
    carregando.value = false
  }
}

const entregasFiltradas = computed(() => {
  const termo = pesquisa.value.trim().toLowerCase()

  return entregas.value.filter(entrega => {
    const correspondePesquisa =
      (entrega.cooperado || '').toLowerCase().includes(termo) ||
      (entrega.cooperado_email || '').toLowerCase().includes(termo) ||
      (entrega.material || '').toLowerCase().includes(termo)

    const correspondeStatus =
      filtroStatus.value === 'Todas' ||
      entrega.status === filtroStatus.value

    return correspondePesquisa && correspondeStatus
  })
})

const totalPeso = computed(() =>
  entregasFiltradas.value.reduce(
    (total, entrega) =>
      total + Number(
        entrega.peso_confirmado ?? entrega.peso ?? 0
      ),
    0
  )
)

function formatarData(data) {
  if (!data) return '-'
  return data.split('-').reverse().join('/')
}

onMounted(carregarEntregas)
</script>

<template>
  <div class="historico">
    <div class="cabecalho">
      <div>
        <h2>Histórico de entregas</h2>
        <p>Consulte todas as entregas registradas pela cooperativa.</p>
      </div>
      <History />
    </div>

    <div class="resumo">
      <div>
        <span>Total de registros</span>
        <strong>{{ entregasFiltradas.length }}</strong>
      </div>

      <div>
        <span>Peso total</span>
        <strong>{{ totalPeso.toFixed(2) }} kg</strong>
      </div>
    </div>

    <div class="filtros">
      <div class="pesquisa">
        <Search />
        <input
          v-model="pesquisa"
          placeholder="Buscar cooperado, e-mail ou material..."
        />
      </div>

      <select v-model="filtroStatus">
        <option>Todas</option>
        <option>Pendente</option>
        <option>Confirmada</option>
      </select>
    </div>

    <div class="tabela-container">
      <div v-if="carregando" class="vazio">
        Carregando histórico...
      </div>

      <div v-else-if="erro" class="vazio">
        <p>{{ erro }}</p>
        <button @click="carregarEntregas">
          Tentar novamente
        </button>
      </div>

      <div
        v-else-if="entregasFiltradas.length === 0"
        class="vazio"
      >
        <Recycle />
        <strong>Nenhuma entrega encontrada</strong>
        <p>Os registros aparecerão aqui quando forem cadastrados.</p>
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
            <tr
              v-for="entrega in entregasFiltradas"
              :key="entrega.id"
            >
              <td>
                <strong>{{ entrega.cooperado }}</strong>
                <small>{{ entrega.cooperado_email }}</small>
              </td>

              <td>{{ entrega.material }}</td>

              <td>
                {{
                  Number(
                    entrega.peso_confirmado ?? entrega.peso
                  ).toFixed(2)
                }} kg
              </td>

              <td>{{ formatarData(entrega.data) }}</td>

              <td>
                <span
                  :class="
                    entrega.status === 'Confirmada'
                      ? 'confirmada'
                      : 'pendente'
                  "
                >
                  {{ entrega.status }}
                </span>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<style scoped>
.historico {
  display: flex;
  flex-direction: column;
  gap: 22px;
}

.cabecalho {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.cabecalho h2 {
  font-size: 21px;
  margin: 0 0 7px;
}

.cabecalho p {
  font-size: 13px;
  color: #75867a;
}

.cabecalho > svg {
  width: 35px;
  height: 35px;
  color: #39915d;
}

.resumo {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 15px;
}

.resumo > div {
  background: white;
  border: 1px solid #e2e9de;
  border-radius: 10px;
  padding: 20px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.resumo span {
  font-size: 12px;
  color: #75867a;
}

.resumo strong {
  font-size: 25px;
}

.filtros {
  display: flex;
  gap: 12px;
}

.pesquisa {
  flex: 1;
  display: flex;
  align-items: center;
  gap: 10px;
  background: white;
  border: 1px solid #dce5d9;
  border-radius: 7px;
  padding: 0 12px;
}

.pesquisa svg {
  width: 18px;
  color: #75867a;
}

.pesquisa input {
  width: 100%;
  padding: 12px 0;
  border: 0;
  outline: none;
  font: inherit;
  font-size: 13px;
  color: #173e2e;
}

.filtros select {
  padding: 12px;
  border: 1px solid #dce5d9;
  border-radius: 7px;
  background: white;
  color: #173e2e;
}

.tabela-container {
  background: white;
  border: 1px solid #e2e9de;
  border-radius: 10px;
  padding: 20px;
}

.tabela-scroll {
  overflow-x: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
  font-size: 13px;
}

th, td {
  padding: 15px 10px;
  text-align: left;
  border-bottom: 1px solid #edf0ea;
  white-space: nowrap;
}

th {
  color: #75867a;
  font-weight: 600;
}

td small {
  display: block;
  color: #75867a;
  margin-top: 5px;
}

.pendente,
.confirmada {
  padding: 5px 9px;
  border-radius: 20px;
  font-size: 11px;
}

.pendente {
  background: #fff2d5;
  color: #a16a0c;
}

.confirmada {
  background: #e6f0df;
  color: #25804c;
}

.vazio {
  min-height: 200px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-direction: column;
  gap: 10px;
  color: #75867a;
  text-align: center;
  font-size: 13px;
}

.vazio svg {
  color: #39915d;
  width: 35px;
  height: 35px;
}

.vazio p {
  margin: 0;
}

.vazio button {
  background: #124632;
  color: white;
  border: none;
  border-radius: 7px;
  padding: 10px 15px;
  cursor: pointer;
}

@media (max-width: 600px) {
  .filtros {
    flex-direction: column;
  }

  .resumo {
    gap: 8px;
  }
}
</style>
