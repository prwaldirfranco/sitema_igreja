import json
import os

CAMINHO_USUARIOS = "data/usuarios.json"

def verificar_credenciais(usuario, senha):
    if not os.path.exists(CAMINHO_USUARIOS):
        return False

    with open(CAMINHO_USUARIOS, "r", encoding="utf-8") as f:
        usuarios = json.load(f)

    for user in usuarios:
        if user["usuario"] == usuario and user["senha"] == senha:
            return True
    return False
