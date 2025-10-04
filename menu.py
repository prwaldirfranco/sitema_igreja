import streamlit as st
import importlib
import json
from datetime import datetime

def carregar_config():
    try:
        with open("data/config.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return {"nome_igreja": "Nome da Igreja", "logo": "data/logo_igreja.png"}

def carregar_membros():
    try:
        with open("data/membros.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

def carregar_eventos():
    try:
        with open("data/eventos.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

def carregar_ministerios():
    try:
        with open("data/ministerios.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

def mostrar_menu():
    config = carregar_config()
    nome_igreja = config.get("nome_igreja", "Nome da Igreja")
    logo_path = config.get("logo", "data/logo_igreja.png")

    # Sidebar com logo e nome da igreja
    with st.sidebar:
        if logo_path:
            st.image(logo_path, use_container_width=True)
        st.markdown(f"## {nome_igreja}")
        st.markdown("---")

    # Menu lateral
    menu = st.sidebar.radio("Menu", [
        "🏠 Início",
        "👥 Membros",
        "📅 Eventos",
        "💒 Ministérios",
        "💰 Financeiro",
        "📈 Relatórios",
        "📚 Escola Bíblica",
        "📧 Avisos",
        "🧑‍🏫 Discipulado",
        "⚙️ Configurações", "Fomularios"
        
    ])

    st.sidebar.markdown("---")
    if st.sidebar.button("Sair"):
        st.session_state.logado = False
        st.rerun()

    # INÍCIO DO SISTEMA
    if menu == "🏠 Início":
        st.title("📊 Painel Inicial")

        membros = carregar_membros()
        eventos = carregar_eventos()
        eventos = sorted(eventos, key=lambda e: datetime.strptime(e["data"], "%Y-%m-%d"))
        ministerios = carregar_ministerios()
        hoje = datetime.now().strftime("%m-%d")
        mes_atual = datetime.now().strftime("%m")

        aniversariantes_mes = [
            m for m in membros if "nascimento" in m and m["nascimento"].split("-")[1] == mes_atual
        ]

        st.subheader("📅 Próximos Eventos")
        if eventos:
            for ev in eventos[:5]:
                st.markdown(f"- **{ev['titulo']}** em {ev['data']} às {ev['horario']} - {ev['local']}")
        else:
            st.info("Nenhum evento registrado.")

        st.subheader("🎉 Aniversariantes do Mês")
        if aniversariantes_mes:
            for m in aniversariantes_mes:
                data_nasc = datetime.strptime(m["nascimento"], "%Y-%m-%d").strftime("%d/%m")
                st.markdown(f"- {m['nome']} ({data_nasc})")
        else:
            st.info("Nenhum aniversariante neste mês.")

        st.subheader("💒 Ministérios")
        if ministerios:
            for minist in ministerios:
                st.markdown(f"- {minist['nome']} - Líder: {minist.get('responsavel', 'N/A')}")
        else:
            st.info("Nenhum ministério cadastrado.")

    elif menu == "👥 Membros":
        pagina = importlib.import_module("pages_modulos.membros")
        pagina.exibir()
    elif menu == "📅 Eventos":
        pagina = importlib.import_module("pages_modulos.eventos")
        pagina.exibir()
    elif menu == "💒 Ministérios":
        pagina = importlib.import_module("pages_modulos.ministerios")
        pagina.exibir()
    elif menu == "💰 Financeiro":
        pagina = importlib.import_module("pages_modulos.financeiro")
        pagina.exibir()
    elif menu == "📈 Relatórios":
        pagina = importlib.import_module("pages_modulos.relatorios")
        pagina.exibir()
    elif menu == "📚 Escola Bíblica":
        pagina = importlib.import_module("pages_modulos.escola_biblica")
        pagina.exibir()
    elif menu == "📧 Avisos":
        pagina = importlib.import_module("pages_modulos.avisos")
        pagina.exibir()
    elif menu == "🧑‍🏫 Discipulado":
        pagina = importlib.import_module("pages_modulos.discipulado")
        pagina.exibir()
    elif menu == "⚙️ Configurações":
        pagina = importlib.import_module("pages_modulos.configuracoes")
        pagina.exibir()
    elif menu == "Formularios":
        pagina = importlib.import_module("pages_modulos.formularios")
        pagina.exibir()    