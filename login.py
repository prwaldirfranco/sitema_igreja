import streamlit as st
from utils.auth import verificar_credenciais

def login():
    st.title("Login - Sistema Igreja")
    usuario = st.text_input("Usuário")
    senha = st.text_input("Senha", type="password")

    if st.button("Entrar"):
        if verificar_credenciais(usuario, senha):
            st.session_state.logado = True
            st.session_state.usuario = usuario
            st.success("Login realizado com sucesso!")
        else:
            st.error("Usuário ou senha inválidos.")
