
<script setup>
import {
  Recycle,
  ArrowRight,
  ShoppingBasket,
  Leaf
} from 'lucide-vue-next'
</script>

<template>
  <section class="banner">

    <div class="banner-conteudo">

      <div class="etiqueta">
        <Leaf :size="16" />
        Juntos por um futuro melhor
      </div>

      <h1>
        Seu descarte vale
        <span>recompensas.</span>
      </h1>

      <p>
        Recicle seus materiais, acumule EcoPoints
        e economize nas compras do dia a dia.
      </p>

      <div class="banner-botoes">

        <a href="#como-funciona" class="botao-principal">
          Comece a reciclar
          <ArrowRight :size="18" />
        </a>

        <a href="#recompensas" class="botao-secundario">
          Ver recompensas
        </a>

      </div>

    </div>

    <div class="banner-visual">

      <div class="circulo-fundo"></div>

      <div class="cartao-reciclagem">
        <Recycle :size="85" />
      </div>

      <div class="cartao-beneficio">
        <ShoppingBasket :size="30" />

        <div>
          <small>Recicle e economize</small>
          <strong>+ EcoPoints</strong>
        </div>
      </div>

      <Leaf class="folha folha-um" :size="45" />
      <Leaf class="folha folha-dois" :size="65" />

    </div>

  </section>
</template>

<style scoped>
.banner {
  background: linear-gradient(
    110deg,
    #e8f2df,
    #d2e8b8
  );

  border-radius: 20px;
  min-height: 350px;
  display: flex;
  align-items: center;
  overflow: hidden;
  padding: 48px;
  gap: 30px;
}

.banner-conteudo {
  flex: 1;
  position: relative;
  z-index: 1;
}

.etiqueta {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: #d3e7c1;
  color: var(--verde-floresta);
  padding: 8px 14px;
  border-radius: 30px;
  font-size: 12px;
  font-weight: 700;
  text-transform: uppercase;
  margin-bottom: 24px;
}

h1 {
  font-size: clamp(32px, 4vw, 52px);
  line-height: 1.15;
  color: var(--verde-floresta);
  margin-bottom: 20px;
}

h1 span {
  display: block;
  color: var(--verde-principal);
}

p {
  font-size: 17px;
  line-height: 1.7;
  color: #53675a;
  max-width: 500px;
}

.banner-botoes {
  display: flex;
  flex-wrap: wrap;
  gap: 14px;
  margin-top: 30px;
}

.botao-principal,
.botao-secundario {
  display: inline-flex;
  justify-content: center;
  align-items: center;
  gap: 10px;
  padding: 14px 22px;
  border-radius: 8px;
  font-size: 14px;
  font-weight: 600;
  transition: 0.2s;
}

.botao-principal {
  background: var(--verde-floresta);
  color: white;
}

.botao-principal:hover {
  background: var(--verde-principal);
}

.botao-secundario {
  background: transparent;
  border: 1px solid var(--verde-floresta);
  color: var(--verde-floresta);
}

.botao-secundario:hover {
  background: #ffffff80;
}

/* Ilustração do banner */

.banner-visual {
  flex: 0 0 40%;
  height: 280px;
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
}

.circulo-fundo {
  position: absolute;
  width: 280px;
  height: 280px;
  border-radius: 50%;
  background: var(--verde-lima);
  opacity: 0.6;
}

.cartao-reciclagem {
  position: relative;
  width: 180px;
  height: 180px;
  border-radius: 35px;
  background: var(--verde-floresta);
  color: var(--verde-lima);

  display: flex;
  align-items: center;
  justify-content: center;

  transform: rotate(-10deg);
  box-shadow: 0 20px 40px #123d2b25;
}

.cartao-beneficio {
  position: absolute;
  bottom: 20px;
  right: 0;

  background: white;
  color: var(--verde-principal);
  padding: 18px;
  border-radius: 14px;

  display: flex;
  align-items: center;
  gap: 12px;

  box-shadow: 0 10px 25px #123d2b15;
}

.cartao-beneficio div {
  display: flex;
  flex-direction: column;
  gap: 5px;
}

.cartao-beneficio small {
  color: #627267;
  font-size: 12px;
}

.folha {
  position: absolute;
  color: var(--verde-principal);
}

.folha-um {
  top: 15px;
  right: 10px;
  transform: rotate(20deg);
}

.folha-dois {
  bottom: 12px;
  left: 0;
  transform: rotate(-35deg);
}

/* Responsividade */

@media (max-width: 900px) {
  .banner {
    flex-direction: column;
    padding: 32px;
  }

  .banner-visual {
    flex: auto;
    width: 100%;
    max-width: 380px;
  }
}

@media (max-width: 480px) {
  .banner {
    padding: 24px;
  }

  .circulo-fundo {
    width: 200px;
    height: 200px;
  }

  .cartao-reciclagem {
    width: 140px;
    height: 140px;
  }

  .banner-botoes a {
    width: 100%;
  }
}
</style>
