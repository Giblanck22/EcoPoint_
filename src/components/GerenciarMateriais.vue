<script setup>
import { ref, onMounted } from 'vue'
import { Plus, Pencil, Trash2, X, Package } from 'lucide-vue-next'

import {
  listarMateriaisCooperativa,
  cadastrarMaterialCooperativa,
  editarMaterialCooperativa,
  excluirMaterialCooperativa
} from '../services/cooperativa.js'

const emit = defineEmits(['atualizado'])

const materiais = ref([])
const nomeMaterial = ref('')
const pontosMaterial = ref(20)
const materialEditando = ref(null)

const carregando = ref(true)
const processando = ref(false)
const erro = ref('')

async function carregarMateriais() {
  carregando.value = true
  erro.value = ''

  try {
    materiais.value = await listarMateriaisCooperativa()
  } catch (error) {
    erro.value = error.message
  } finally {
    carregando.value = false
  }
}

async function cadastrarMaterial() {
  if (processando.value) return

  const nome = nomeMaterial.value.trim()
  const pontos = Number(pontosMaterial.value)

  if (nome.length < 2 || nome.length > 80) {
    alert('Informe um nome entre 2 e 80 caracteres.')
    return
  }

  if (
    pontosMaterial.value === '' ||
    !Number.isInteger(pontos) ||
    pontos < 0
  ) {
    alert('Informe uma quantidade válida de pontos.')
    return
  }

  const existe = materiais.value.some(
    material =>
      material.nome.toLowerCase() === nome.toLowerCase() &&
      material.id !== materialEditando.value
  )

  if (existe) {
    alert('Esse material já está cadastrado.')
    return
  }

  processando.value = true

  try {
    if (materialEditando.value !== null) {
      await editarMaterialCooperativa(
        materialEditando.value,
        nome,
        pontos
      )
    } else {
      await cadastrarMaterialCooperativa(nome, pontos)
    }

    cancelarEdicao()
    await carregarMateriais()

    emit('atualizado')

    alert('Material salvo com sucesso!')
  } catch (error) {
    alert(error.message)
  } finally {
    processando.value = false
  }
}

function editarMaterial(material) {
  nomeMaterial.value = material.nome
  pontosMaterial.value = material.pontos
  materialEditando.value = material.id
}

function cancelarEdicao() {
  nomeMaterial.value = ''
  pontosMaterial.value = 20
  materialEditando.value = null
}

async function excluirMaterial(id) {
  if (processando.value) return

  const confirmou = window.confirm(
    'Tem certeza que deseja excluir este material?'
  )

  if (!confirmou) return

  processando.value = true

  try {
    await excluirMaterialCooperativa(id)

    if (materialEditando.value === id) {
      cancelarEdicao()
    }

    await carregarMateriais()

    emit('atualizado')

    alert('Material excluído com sucesso!')
  } catch (error) {
    alert(error.message)
  } finally {
    processando.value = false
  }
}

onMounted(carregarMateriais)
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
        {{
          materialEditando !== null
            ? 'Editar material'
            : 'Cadastrar material'
        }}
      </h3>

      <form @submit.prevent="cadastrarMaterial">
        <div class="campos">
          <div class="campo">
            <label for="nomeMaterial">Nome do material</label>

            <input
              id="nomeMaterial"
              v-model="nomeMaterial"
              type="text"
              placeholder="Ex: Garrafas PET"
              minlength="2"
              maxlength="80"
              required
            />
          </div>

          <div class="campo">
            <label for="pontosMaterial">
              EcoPoints por kg
            </label>

            <input
              id="pontosMaterial"
              v-model.number="pontosMaterial"
              type="number"
              min="0"
              step="1"
              required
            />
          </div>
        </div>

        <div class="acoes-formulario">
          <button
            type="submit"
            class="btn-salvar"
            :disabled="processando || carregando || Boolean(erro)"
          >
            <Plus
              v-if="materialEditando === null"
              :size="18"
            />

            {{
              processando
                ? 'Processando...'
                : materialEditando !== null
                  ? 'Salvar alterações'
                  : 'Adicionar material'
            }}
          </button>

          <button
            v-if="materialEditando !== null"
            type="button"
            class="btn-cancelar"
            :disabled="processando"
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

      <div v-if="carregando" class="vazio">
        Carregando materiais...
      </div>

      <div v-else-if="erro" class="vazio">
        <p>{{ erro }}</p>

        <button
          class="btn-salvar"
          @click="carregarMateriais"
        >
          Tentar novamente
        </button>
      </div>

      <div v-else-if="materiais.length === 0" class="vazio">
        <Package :size="35" />
        <p>Nenhum material cadastrado.</p>
      </div>

      <template v-else>
        <div
          v-for="material in materiais"
          :key="material.id"
          class="material-item"
        >
          <div class="material-info">
            <div class="icone-material">
              <Package :size="20" />
            </div>

            <div>
              <strong>{{ material.nome }}</strong>
              <small>{{ material.pontos }} EcoPoints/kg</small>
            </div>
          </div>

          <div class="acoes-material">
            <button
              type="button"
              class="btn-editar"
              :disabled="processando"
              @click="editarMaterial(material)"
              title="Editar material"
            >
              <Pencil :size="17" />
            </button>

            <button
              type="button"
              class="btn-excluir"
              :disabled="processando"
              @click="excluirMaterial(material.id)"
              title="Excluir material"
            >
              <Trash2 :size="17" />
            </button>
          </div>
        </div>
      </template>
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

.campos {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 16px;
}

.campo {
  display: flex;
  flex-direction: column;
  gap: 8px;
  min-width: 0;
}

.campo label {
  font-size: 13px;
  font-weight: 600;
}

.campo input {
  height: 43px;
  width: 100%;
  box-sizing: border-box;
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

.material-info small {
  display: block;
  color: #78877d;
  font-size: 12px;
  margin-top: 5px;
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

button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.vazio {
  padding: 35px;
  text-align: center;
  color: #87958a;
}

.vazio button {
  margin: 12px auto 0;
}

@media (max-width: 650px) {
  .pagina-cabecalho {
    align-items: flex-start;
    flex-direction: column;
  }

  .acoes-formulario {
    flex-wrap: wrap;
  }

  .campos {
    grid-template-columns: 1fr;
  }
}
</style>
