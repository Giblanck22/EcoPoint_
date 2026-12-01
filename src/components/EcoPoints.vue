
<script setup>
import { ref, computed } from 'vue'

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

import { materiais } from '../data/materiais.js'

// Ícones disponíveis
const icones = {
  Newspaper,
  Wine,
  Milk,
  Cog,
  Cylinder
}

// Dados do simulador
const materialSelecionado = ref(3)
const peso = ref(1)

// Localiza o material selecionado
const materialAtual = computed(() => {
  return materiais.find(
    material => material.id === materialSelecionado.value
  )
})

// Calcula os pontos automaticamente
const pontosEstimados = computed(() => {
  const pesoValido = Math.max(0, Number(peso.value) || 0)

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
            :is="icones[material.icone]"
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
          <p>Descubra quanto vale sua próxima entrega.</p>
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

          <small>Sua entrega poderá render</small>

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
