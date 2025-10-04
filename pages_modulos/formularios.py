
import streamlit as st
import json
import uuid
from datetime import datetime
import os

CAMINHO_FORMULARIOS = "data/formularios.json"
CAMINHO_RESPOSTAS = "data/respostas_formularios.json"

def carregar_formularios():
    if os.path.exists(CAMINHO_FORMULARIOS):
        with open(CAMINHO_FORMULARIOS, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def salvar_formularios(formularios):
    with open(CAMINHO_FORMULARIOS, "w", encoding="utf-8") as f:
        json.dump(formularios, f, indent=4, ensure_ascii=False)

def exibir():
    st.title("📝 Formulários")

    aba = st.radio("Escolha uma opção:", ["➕ Criar Formulário", "📋 Meus Formulários"])

    if aba == "➕ Criar Formulário":
        with st.form("form_criar_formulario"):
            titulo = st.text_input("Título do Formulário")
            descricao = st.text_area("Descrição")
            campos = st.multiselect("Campos do Formulário", ["Nome", "Telefone", "Email", "Observações"], default=["Nome", "Telefone"])
            enviado = st.form_submit_button("💾 Salvar Formulário")

            if enviado:
                formularios = carregar_formularios()
                novo_formulario = {
                    "id": str(uuid.uuid4()),
                    "titulo": titulo,
                    "descricao": descricao,
                    "campos": [c.lower() for c in campos],
                    "criado_em": str(datetime.now()),
                    "ativo": True
                }
                formularios.append(novo_formulario)
                salvar_formularios(formularios)
                st.success("✅ Formulário criado com sucesso!")

    elif aba == "📋 Meus Formulários":
        formularios = carregar_formularios()

        if not formularios:
            st.info("Nenhum formulário criado ainda.")
            return

        for f in formularios:
            with st.expander(f"{f['titulo']}"):
                st.markdown(f"**Descrição:** {f['descricao']}")
                st.markdown(f"**Criado em:** {f['criado_em']}")
                st.markdown(f"**Campos:** {', '.join(f['campos']).title()}")

                col1, col2, col3 = st.columns(3)
                with col1:
                    st.button("📨 Ver Respostas", key=f"respostas_{f['id']}")
                with col2:
                    st.code(f"/formulario_publico.py?id={f['id']}", language='text')
                with col3:
                    if st.button("🗑️ Excluir", key=f"del_{f['id']}"):
                        formularios = [x for x in formularios if x["id"] != f["id"]]
                        salvar_formularios(formularios)
                        st.success("Formulário excluído com sucesso.")
                        st.rerun()
