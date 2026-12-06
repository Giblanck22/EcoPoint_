<script setup>
import {
  ref,
  computed,
  onMounted,
  watch
} from 'vue'

import {
  Newspaper,
  Wine,
  Milk,
  Cog,
  Cylinder,
  Calculator,
  Coins,
  Info
} from 'lucide-vue-next'

import {
  materiais,
  carregarMateriais
} from '../data/materiais.js'

// Ícones disponíveis
const icones = {
  Newspaper,
  Wine,
  Milk,
  Cog,
  Cylinder
}

// Estados do componente
const materialSelecionado = ref(null)
const peso = ref(1)
const carregando = ref(true)
const erro = ref('')

// Localiza o material selecionado
const materialAtual = computed(() => {
  return materiais.find(
    material =>
      material.id === materialSelecionado.value
  )
})

// Atualiza a seleção quando os materiais mudarem
watch(
  materiais,
  () => {
    const existe = materiais.some(
      material =>
        material.id === materialSelecionado.value
    )

    if (!existe) {
      materialSelecionado.value =
        materiais.find(
          material => material.nome === 'Plástico'
        )?.id ?? materiais[0]?.id ?? null
    }
  },
  { immediate: true }
)

// Calcula os pontos automaticamente
const pontosEstimados = computed(() => {
  if (!materialAtual.value) {
    return 0
  }

  const pesoValido = Math.max(
    0,
    Number(peso.value) || 0
  )

  return Math.floor(
    pesoValido * materialAtual.value.pontos
  )
})

// Conversão para reais
const valorEstimado = computed(() => {
  return (pontosEstimados.value / 100)
    .toLocaleString('pt-BR', {
      style: 'currency',
      currency: 'BRL'
    })
})

// Busca os materiais no back-end
async function carregarDados() {
  carregando.value = true
  erro.value = ''

  try {
    await carregarMateriais()
  } catch (error) {
    erro.value = error.message

    console.error(
      'Erro ao carregar materiais:',
      error
    )
  } finally {
    carregando.value = false
  }
}

// Carrega os materiais ao abrir a página
onMounted(() => {
  carregarDados()
})
</script>

<template>
  <section id="ecopoints" class="ecopoints">

    <div class="secao-titulo">
      <span>TRANSFORME RESÍDUOS EM BENEFÍCIOS</span>

      <h2>Cada material tem seu valor.</h2>

      <p>
        Conheça os materiais aceitos e descubra
        quanto você pode ganhar.
      </p>
    </div>

    <!-- Carregamento -->

    <div
      v-if="carregando"
      class="status-carregando"
    >
      <div class="spinner"></div>

      Carregando materiais recicláveis...
    </div>

    <!-- Mensagem de erro -->

    <div
      v-else-if="erro"
      class="status-erro"
      role="alert"
    >
      <p>{{ erro }}</p>

      <button
        type="button"
        @click="carregarDados"
      >
        Tentar novamente
      </button>
    </div>

    <!-- Nenhum material cadastrado -->

    <div
      v-else-if="materiais.length === 0"
      class="status-vazio"
    >
      Nenhum material reciclável cadastrado.
    </div>

    <template v-else>

      <!-- Cards dos materiais -->

      <div class="materiais-grid">

        <article
          v-for="material in materiais"
          :key="material.id"
          class="material-card"
        >

          <div
            class="material-icone"
            :style="{
              color: material.cor,
              backgroundColor: material.cor + '18'
            }"
          >
            <component
              :is="icones[material.icone] || Cylinder"
              :size="34"
            />
          </div>

          <h3>{{ material.nome }}</h3>

          <strong>{{ material.pontos }}</strong>

          <small>EcoPoints/kg</small>

        </article>

      </div>

      <!-- Simulador -->

      <div class="simulador">

        <div class="simulador-titulo">
          <Calculator :size="32" />

          <div>
            <h3>Simule seus EcoPoints</h3>

            <p>
              Descubra quanto vale sua próxima entrega.
            </p>
          </div>
        </div>

        <div class="simulador-conteudo">

          <div class="campos">

            <div class="campo">
              <label for="material">
                Material reciclável
              </label>

              <select
                id="material"
                v-model="materialSelecionado"
              >
                <option
                  v-for="material in materiais"
                  :key="material.id"
                  :value="material.id"
                >
                  {{ material.nome }}
                </option>
              </select>
            </div>

            <div class="campo">
              <label for="peso">
                Peso estimado (kg)
              </label>

              <input
                id="peso"
                v-model.number="peso"
                type="number"
                min="0"
                step="0.1"
                placeholder="Digite o peso"
              />
            </div>

          </div>

          <div class="resultado">

            <Coins :size="36" />

            <small>
              Sua entrega poderá render
            </small>

            <strong>
              {{ pontosEstimados.toLocaleString('pt-BR') }}
            </strong>

            <span>EcoPoints</span>

            <p>
              Equivalente a {{ valorEstimado }}
              em saldo de pontos
            </p>

          </div>

        </div>

        <div class="aviso">
          <Info :size="18" />

          <p>
            A pontuação definitiva será confirmada
            pela cooperativa após a pesagem.
          </p>
        </div>

      </div>

    </template>

  </section>
</template>

<style scoped>
.ecopoints {
  margin-top: 56px;
  scroll-margin-top: 30px;
}

.secao-titulo {
  margin-bottom: 28px;
}

.secao-titulo span {
  color: var(--verde-principal);
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 1px;
}

.secao-titulo h2 {
  color: var(--verde-floresta);
  font-size: 30px;
  margin: 10px 0;
}

.secao-titulo p {
  color: #627267;
  font-size: 15px;
}

/* Cards dos materiais */

.materiais-grid {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 24px;
}

.material-card {
  background: white;
  border: 1px solid #dfe8db;
  border-radius: 16px;
  padding: 28px 16px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
  transition: 0.25s;
}

.material-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 25px #123d2b15;
}

.material-icone {
  padding: 18px;
  border-radius: 14px;
  display: flex;
}

.material-card h3 {
  color: var(--verde-floresta);
  font-size: 18px;
}

.material-card strong {
  color: var(--verde-principal);
  font-size: 34px;
}

.material-card small {
  color: #627267;
  font-size: 13px;
}

/* Simulador */

.simulador {
  margin-top: 28px;
  background: white;
  border: 1px solid #dfe8db;
  border-radius: 18px;
  padding: 32px;
}

.simulador-titulo {
  display: flex;
  align-items: center;
  gap: 16px;
  color: var(--verde-principal);
  margin-bottom: 28px;
}

.simulador-titulo h3 {
  color: var(--verde-floresta);
  font-size: 24px;
  margin-bottom: 6px;
}

.simulador-titulo p {
  color: #627267;
  font-size: 14px;
}

.simulador-conteudo {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 32px;
  align-items: center;
}

.campos {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.campo {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.campo label {
  color: var(--verde-floresta);
  font-size: 14px;
  font-weight: 600;
}

.campo select,
.campo input {
  width: 100%;
  padding: 15px;
  border: 1px solid #dfe8db;
  border-radius: 8px;
  background: #f5f8f3;
  color: var(--verde-floresta);
  font-size: 16px;
  outline: none;
}

.campo select:focus,
.campo input:focus {
  border-color: var(--verde-principal);
}

/* Resultado */

.resultado {
  background: var(--verde-floresta);
  color: var(--verde-lima);
  border-radius: 14px;
  padding: 30px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 10px;
  text-align: center;
}

.resultado small {
  color: white;
}

.resultado strong {
  font-size: 52px;
  line-height: 1;
}

.resultado span {
  font-size: 20px;
  font-weight: bold;
}

.resultado p {
  color: white;
  font-size: 13px;
  margin-top: 10px;
}

.aviso {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-top: 24px;
  font-size: 13px;
  color: #627267;
}

/* Estados de carregamento */

.status-carregando,
.status-vazio {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
  padding: 30px;
  background: white;
  border: 1px solid #dfe8db;
  border-radius: 12px;
  color: #627267;
  font-size: 14px;
}

.spinner {
  width: 22px;
  height: 22px;
  border: 3px solid #dfe8db;
  border-top-color: var(--verde-principal);
  border-radius: 50%;
  animation: girar 0.8s linear infinite;
}

@keyframes girar {
  to {
    transform: rotate(360deg);
  }
}

/* Mensagem de erro */

.status-erro {
  background: #fef2f2;
  border: 1px solid #fecaca;
  border-radius: 12px;
  padding: 20px;
  color: #b91c1c;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  flex-wrap: wrap;
}

.status-erro button {
  background: #b91c1c;
  color: white;
  border: none;
  border-radius: 8px;
  padding: 10px 16px;
  cursor: pointer;
}

/* Responsividade */

@media (max-width: 1000px) {
  .materiais-grid {
    grid-template-columns: repeat(3, 1fr);
  }
}

@media (max-width: 700px) {
  .materiais-grid {
    grid-template-columns: repeat(2, 1fr);
  }

  .simulador-conteudo {
    grid-template-columns: 1fr;
  }

  .simulador {
    padding: 20px;
  }
}
</style>
