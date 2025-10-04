import streamlit as st
import os
import json
import uuid
from datetime import datetime

CAMINHO_FINANCEIRO = "data/financeiro.json"
CAMINHO_MEMBROS = "data/membros.json"

# Utilitários
def carregar_json(caminho):
    if os.path.exists(caminho):
        try:
            with open(caminho, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []
    return []

def salvar_json(dados, caminho):
    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)

# Interface principal
def exibir():
    st.title("💰 Financeiro da Igreja")

    aba = st.radio("Escolha uma opção:", ["➕ Registrar Movimento", "📋 Histórico"])

    dados = carregar_json(CAMINHO_FINANCEIRO)
    membros = carregar_json(CAMINHO_MEMBROS)
    nomes_membros = [m["nome"] for m in membros]

    if aba == "➕ Registrar Movimento":
        with st.form("form_financeiro", clear_on_submit=True):
            tipo = st.selectbox("Tipo", ["Entrada", "Saída"])
            categoria = st.selectbox("Categoria", ["Dízimo", "Oferta", "Doação", "Despesa", "Outro"])
            mes_referencia = st.selectbox("📅 Mês de Referência", [
                "Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho",
                "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"
            ])
            valor = st.number_input("Valor (R$)", min_value=0.0, format="%.2f")
            data = st.date_input("Data")
            descricao = st.text_input("Descrição")
            observacoes = st.text_area("Observações")

            dizimista = ""
            if categoria == "Dízimo":
                if nomes_membros:
                    dizimista = st.selectbox("Selecione o membro dizimista", nomes_membros)
                else:
                    st.warning("⚠️ Nenhum membro cadastrado para vincular como dizimista.")

            enviado = st.form_submit_button("💾 Salvar Registro")

            if enviado:
                novo = {
                    "id": str(uuid.uuid4()),
                    "tipo": tipo,
                    "categoria": categoria,
                    "valor": valor,
                    "data": str(data),
                    "mes_referencia": mes_referencia,
                    "descricao": descricao,
                    "observacoes": observacoes,
                    "dizimista": dizimista,
                    "registrado_em": str(datetime.now())
                }
                dados.append(novo)
                salvar_json(dados, CAMINHO_FINANCEIRO)
                st.success("✅ Registro salvo com sucesso!")

    elif aba == "📋 Histórico":
        if not dados:
            st.info("Nenhuma movimentação registrada ainda.")
            return

        total_entradas = sum(d["valor"] for d in dados if d["tipo"] == "Entrada")
        total_saidas = sum(d["valor"] for d in dados if d["tipo"] == "Saída")
        saldo = total_entradas - total_saidas

        st.metric("💸 Entradas", f"R$ {total_entradas:,.2f}")
        st.metric("💵 Saídas", f"R$ {total_saidas:,.2f}")
        st.metric("📊 Saldo Atual", f"R$ {saldo:,.2f}")

        for mov in sorted(dados, key=lambda x: x["data"], reverse=True):
            cor = "🟢" if mov["tipo"] == "Entrada" else "🔴"
            with st.expander(f"{cor} {mov['data']} - {mov['categoria']} ({mov['tipo']}) - R$ {mov['valor']:.2f}"):
                st.markdown(f"**Mês de Referência:** {mov.get('mes_referencia', '-')}")
                st.markdown(f"**Descrição:** {mov['descricao']}")
                if mov.get("dizimista"):
                    st.markdown(f"**Dizimista:** {mov['dizimista']}")
                st.markdown(f"**Observações:** {mov['observacoes']}")
                st.markdown(f"**Registrado em:** {mov['registrado_em']}")

                if st.button("🗑️ Excluir", key=f"excluir_{mov['id']}"):
                    dados = [m for m in dados if m["id"] != mov["id"]]
                    salvar_json(dados, CAMINHO_FINANCEIRO)
                    st.success("Movimentação excluída com sucesso.")
                    st.rerun()
