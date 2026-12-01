
<script setup>
import {
  Recycle,
  Coins,
  ShoppingBasket
} from 'lucide-vue-next'

const etapas = [
  {
    numero: '01',
    titulo: 'Entregue',
    descricao:
      'Leve seus materiais recicláveis até um EcoHub.',
    icone: Recycle
  },
  {
    numero: '02',
    titulo: 'Acumule',
    descricao:
      'Receba EcoPoints de acordo com o material e o peso.',
    icone: Coins
  },
  {
    numero: '03',
    titulo: 'Economize',
    descricao:
      'Troque seus pontos por descontos no mercado parceiro.',
    icone: ShoppingBasket
  }
]
</script>

<template>
  <section id="como-funciona" class="como-funciona">

    <div class="titulo-secao">
      <h2>Como funciona o EcoPoint?</h2>

      <p>
        Em três passos, você transforma
        reciclagem em benefícios.
      </p>
    </div>

    <div class="etapas">

      <article
        v-for="etapa in etapas"
        :key="etapa.numero"
        class="card-etapa"
      >

        <div class="card-topo">

          <div class="icone">
            <component
              :is="etapa.icone"
              :size="30"
            />
          </div>

          <span class="numero">
            {{ etapa.numero }}
          </span>

        </div>

        <h3>{{ etapa.titulo }}</h3>

        <p>{{ etapa.descricao }}</p>

      </article>

    </div>

  </section>
</template>

<style scoped>
.como-funciona {
  margin-top: 48px;
  scroll-margin-top: 30px;
}

.titulo-secao {
  text-align: center;
  margin-bottom: 28px;
}

.titulo-secao h2 {
  font-size: 28px;
  color: var(--verde-floresta);
  margin-bottom: 10px;
}

.titulo-secao p {
  color: #627267;
  font-size: 15px;
}

.etapas {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
}

.card-etapa {
  background: white;
  border: 1px solid #e0e8dd;
  border-radius: 16px;
  padding: 26px;
  transition: 0.2s;
}

.card-etapa:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 20px #123d2b0d;
}

.card-topo {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 20px;
}

.icone {
  background: #e5f0dd;
  color: var(--verde-principal);
  width: 60px;
  height: 60px;
  border-radius: 12px;

  display: flex;
  align-items: center;
  justify-content: center;
}

.numero {
  color: #d3e3d1;
  font-size: 36px;
  font-weight: 700;
}

h3 {
  color: var(--verde-floresta);
  font-size: 21px;
  margin-bottom: 10px;
}

.card-etapa p {
  color: #627267;
  font-size: 15px;
  line-height: 1.6;
}

@media (max-width: 768px) {
  .etapas {
    grid-template-columns: 1fr;
  }
}
</style>
