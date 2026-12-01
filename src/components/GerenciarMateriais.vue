
<script setup>
import { ref, onMounted } from 'vue'
import { Plus, Pencil, Trash2, X, Package } from 'lucide-vue-next'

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

const materiais = ref([])
const nomeMaterial = ref('')
const materialEditando = ref(null)

onMounted(() => {
  const salvos = localStorage.getItem('ecopoint_materiais')

  materiais.value = salvos
    ? JSON.parse(salvos)
    : materiaisPadrao.map((nome, index) => ({
        id: index + 1,
        nome
      }))

  salvarMateriais()
})

function salvarMateriais() {
  localStorage.setItem(
    'ecopoint_materiais',
    JSON.stringify(materiais.value)
  )
}

function cadastrarMaterial() {
  const nome = nomeMaterial.value.trim()

  if (!nome) {
    alert('Digite o nome do material.')
    return
  }

  const existe = materiais.value.some(
    material => material.nome.toLowerCase() === nome.toLowerCase()
  )

  if (existe) {
    alert('Esse material já está cadastrado.')
    return
  }

  if (materialEditando.value !== null) {
    const material = materiais.value.find(
      item => item.id === materialEditando.value
    )

    if (material) material.nome = nome

    materialEditando.value = null
  } else {
    materiais.value.push({
      id: Date.now(),
      nome
    })
  }

  nomeMaterial.value = ''
  salvarMateriais()
}

function editarMaterial(material) {
  nomeMaterial.value = material.nome
  materialEditando.value = material.id
}

function cancelarEdicao() {
  nomeMaterial.value = ''
  materialEditando.value = null
}

function excluirMaterial(id) {
  const confirmar = confirm(
    'Tem certeza que deseja excluir este material?'
  )

  if (!confirmar) return

  materiais.value = materiais.value.filter(
    material => material.id !== id
  )

  salvarMateriais()

  if (materialEditando.value === id) {
    cancelarEdicao()
  }
}
</script>

<template>
  <div class="materiais-container">
    <div class="pagina-cabecalho">
      <div>
        <h2>Gerenciamento de materiais</h2>
        <p>Cadastre e organize os materiais recebidos pela cooperativa.</p>
      </div>

      <div class="total-materiais">
        <Package :size="20" />
        <span>{{ materiais.length }} materiais cadastrados</span>
      </div>
    </div>

    <div class="formulario-material">
      <h3>
        {{ materialEditando !== null ? 'Editar material' : 'Cadastrar material' }}
      </h3>

      <form @submit.prevent="cadastrarMaterial">
        <div class="campo">
          <label for="nomeMaterial">Nome do material</label>
          <input
            id="nomeMaterial"
            v-model="nomeMaterial"
            type="text"
            placeholder="Ex: Garrafas PET"
          />
        </div>

        <div class="acoes-formulario">
          <button type="submit" class="btn-salvar">
            <Plus v-if="materialEditando === null" :size="18" />
            {{ materialEditando !== null ? 'Salvar alterações' : 'Adicionar material' }}
          </button>

          <button
            v-if="materialEditando !== null"
            type="button"
            class="btn-cancelar"
            @click="cancelarEdicao"
          >
            <X :size="18" />
            Cancelar
          </button>
        </div>
      </form>
    </div>

    <div class="lista-materiais">
      <div class="lista-cabecalho">
        <h3>Materiais cadastrados</h3>
        <span>{{ materiais.length }} itens</span>
      </div>

      <div v-if="materiais.length === 0" class="vazio">
        <Package :size="35" />
        <p>Nenhum material cadastrado.</p>
      </div>

      <div
        v-for="material in materiais"
        :key="material.id"
        class="material-item"
      >
        <div class="material-info">
          <div class="icone-material">
            <Package :size="20" />
          </div>

          <span>{{ material.nome }}</span>
        </div>

        <div class="acoes-material">
          <button
            type="button"
            class="btn-editar"
            @click="editarMaterial(material)"
            title="Editar material"
          >
            <Pencil :size="17" />
          </button>

          <button
            type="button"
            class="btn-excluir"
            @click="excluirMaterial(material.id)"
            title="Excluir material"
          >
            <Trash2 :size="17" />
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.materiais-container {
  width: 100%;
  color: #263b30;
}

.pagina-cabecalho {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 20px;
  margin-bottom: 25px;
}

.pagina-cabecalho h2 {
  font-size: 24px;
  margin: 0 0 7px;
}

.pagina-cabecalho p {
  color: #78877d;
  margin: 0;
  font-size: 14px;
}

.total-materiais {
  display: flex;
  align-items: center;
  gap: 9px;
  background: #e8f1e7;
  color: #286044;
  padding: 12px 16px;
  border-radius: 10px;
  font-size: 13px;
  font-weight: 600;
}

.formulario-material,
.lista-materiais {
  background: white;
  border: 1px solid #e8eee7;
  border-radius: 13px;
  padding: 23px;
  margin-bottom: 22px;
}

.formulario-material h3,
.lista-cabecalho h3 {
  margin: 0;
  font-size: 17px;
}

.formulario-material form {
  margin-top: 20px;
}

.campo {
  display: flex;
  flex-direction: column;
  gap: 8px;
  max-width: 500px;
}

.campo label {
  font-size: 13px;
  font-weight: 600;
}

.campo input {
  height: 43px;
  border: 1px solid #dce5dc;
  border-radius: 8px;
  padding: 0 13px;
  outline: none;
  font-size: 14px;
}

.campo input:focus {
  border-color: #36764e;
}

.acoes-formulario {
  display: flex;
  gap: 10px;
  margin-top: 17px;
}

.btn-salvar,
.btn-cancelar {
  border: none;
  border-radius: 8px;
  padding: 11px 16px;
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
  font-size: 13px;
  font-weight: 600;
}

.btn-salvar {
  background: #18583b;
  color: white;
}

.btn-cancelar {
  background: #edf1ed;
  color: #405247;
}

.lista-cabecalho {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.lista-cabecalho span {
  color: #839087;
  font-size: 13px;
}

.material-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 14px 0;
  border-top: 1px solid #edf1ed;
}

.material-info {
  display: flex;
  align-items: center;
  gap: 12px;
  font-size: 14px;
  font-weight: 500;
}

.icone-material {
  width: 38px;
  height: 38px;
  background: #edf5ed;
  color: #36764e;
  border-radius: 9px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.acoes-material {
  display: flex;
  gap: 8px;
}

.acoes-material button {
  width: 34px;
  height: 34px;
  border: none;
  border-radius: 7px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
}

.btn-editar {
  background: #edf3ed;
  color: #36764e;
}

.btn-excluir {
  background: #fff0ed;
  color: #d45b4c;
}

.vazio {
  padding: 35px;
  text-align: center;
  color: #87958a;
}

@media (max-width: 650px) {
  .pagina-cabecalho {
    align-items: flex-start;
    flex-direction: column;
  }

  .acoes-formulario {
    flex-wrap: wrap;
  }
}
</style>
