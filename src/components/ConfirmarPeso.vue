
<script setup>
import { ref, onMounted } from 'vue'
import { Scale, CheckCircle, Recycle } from 'lucide-vue-next'

const entregas = ref([])
const pesos = ref({})

function carregarEntregas() {
  try {
    entregas.value = JSON.parse(
      localStorage.getItem('ecopoint_entregas') || '[]'
    )
  } catch {
    entregas.value = []
  }
}

function confirmarPeso(entrega) {
  const peso = Number(pesos.value[entrega.id])

  if (!peso || peso <= 0) {
    alert('Informe um peso válido.')
    return
  }

  const index = entregas.value.findIndex(item => item.id === entrega.id)

  if (index === -1) return

  entregas.value[index].pesoConfirmado = peso
  entregas.value[index].status = 'Confirmada'

  localStorage.setItem(
    'ecopoint_entregas',
    JSON.stringify(entregas.value)
  )

  alert('Peso confirmado com sucesso!')
  carregarEntregas()
}

onMounted(carregarEntregas)
</script>

<template>
  <div class="confirmacao">
    <div class="titulo">
      <div>
        <h2>Confirmação de peso</h2>
        <p>Confira e confirme o peso dos materiais recebidos.</p>
      </div>
      <Scale />
    </div>

    <div class="resumo">
      <div>
        <span>Entregas pendentes</span>
        <strong>{{ entregas.filter(e => e.status === 'Pendente').length }}</strong>
      </div>
      <div>
        <span>Entregas confirmadas</span>
        <strong>{{ entregas.filter(e => e.status === 'Confirmada').length }}</strong>
      </div>
    </div>

    <div v-if="entregas.filter(e => e.status === 'Pendente').length === 0" class="vazio">
      <CheckCircle />
      <strong>Nenhuma entrega pendente</strong>
      <p>As entregas aguardando confirmação aparecerão aqui.</p>
    </div>

    <div
      v-for="entrega in entregas.filter(e => e.status === 'Pendente')"
      :key="entrega.id"
      class="entrega-card"
    >
      <div class="entrega-info">
        <div class="icone"><Recycle /></div>
        <div>
          <strong>{{ entrega.cooperado }}</strong>
          <p>{{ entrega.material }} · {{ entrega.data.split('-').reverse().join('/') }}</p>
          <small>Peso informado: {{ Number(entrega.peso).toFixed(2) }} kg</small>
        </div>
      </div>

      <form @submit.prevent="confirmarPeso(entrega)">
        <label>Peso confirmado (kg)</label>
        <div class="campo-peso">
          <input
            v-model="pesos[entrega.id]"
            type="number"
            min="0.01"
            step="0.01"
            placeholder="Informe o peso real"
            required
          />
          <button type="submit">Confirmar peso</button>
        </div>
      </form>
    </div>

    <div v-if="entregas.some(e => e.status === 'Confirmada')" class="confirmadas">
      <h3>Entregas já confirmadas</h3>

      <div
        v-for="entrega in entregas.filter(e => e.status === 'Confirmada')"
        :key="entrega.id"
        class="confirmada-item"
      >
        <CheckCircle />
        <div>
          <strong>{{ entrega.cooperado }}</strong>
          <p>{{ entrega.material }} · {{ Number(entrega.pesoConfirmado).toFixed(2) }} kg</p>
        </div>
        <span>Confirmada</span>
      </div>
    </div>
  </div>
</template>

<style scoped>
.confirmacao {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.titulo {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.titulo h2 {
  font-size: 21px;
  margin: 0 0 7px;
}

.titulo p {
  color: #75867a;
  font-size: 13px;
}

.titulo > svg {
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
  padding: 20px;
  border-radius: 10px;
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

.entrega-card, .confirmadas {
  background: white;
  border: 1px solid #e2e9de;
  padding: 22px;
  border-radius: 10px;
}

.entrega-info {
  display: flex;
  align-items: center;
  gap: 14px;
  margin-bottom: 20px;
}

.icone {
  background: #e6f0df;
  color: #25804c;
  width: 42px;
  height: 42px;
  display: grid;
  place-items: center;
  border-radius: 9px;
}

.entrega-info strong, .confirmada-item strong {
  font-size: 14px;
}

.entrega-info p, .confirmada-item p {
  font-size: 12px;
  color: #75867a;
  margin: 5px 0;
}

.entrega-info small {
  font-size: 12px;
  color: #39915d;
}

.entrega-card label {
  display: block;
  font-size: 12px;
  font-weight: 600;
  margin-bottom: 8px;
}

.campo-peso {
  display: flex;
  gap: 10px;
}

.campo-peso input {
  flex: 1;
  min-width: 0;
  padding: 12px;
  border: 1px solid #dce5d9;
  border-radius: 7px;
  outline-color: #39915d;
}

.campo-peso button {
  background: #124632;
  color: white;
  border: 0;
  border-radius: 7px;
  padding: 12px 18px;
  cursor: pointer;
}

.vazio {
  background: white;
  padding: 40px 20px;
  border-radius: 10px;
  text-align: center;
  color: #75867a;
}

.vazio svg {
  color: #39915d;
  width: 35px;
  height: 35px;
  margin-bottom: 12px;
}

.vazio strong { display: block; }
.vazio p { font-size: 12px; }

.confirmadas h3 {
  font-size: 15px;
  margin: 0 0 18px;
}

.confirmada-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 13px 0;
  border-top: 1px solid #edf0ea;
}

.confirmada-item > svg {
  color: #39915d;
  width: 20px;
}

.confirmada-item > span {
  margin-left: auto;
  color: #25804c;
  font-size: 11px;
  background: #e6f0df;
  padding: 6px 9px;
  border-radius: 20px;
}

@media(max-width: 600px) {
  .campo-peso {
    flex-direction: column;
  }

  .resumo {
    gap: 8px;
  }
}
</style>
