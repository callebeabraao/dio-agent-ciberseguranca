#!/usr/bin/env python3
"""
Login CORRIGIDO — consulta parametrizada e senha com hash.

Correções em relação a app_vulneravel.py:
1. Consulta parametrizada (?): a entrada do usuário é tratada como DADO,
   nunca como parte do comando SQL. Isso mitiga o SQL Injection.
2. Senha armazenada como hash com salt (PBKDF2), nunca em texto puro.
"""

import hashlib
import hmac
import os
import sqlite3

ITERACOES = 200_000


def gerar_hash(senha: str, salt: bytes) -> bytes:
    return hashlib.pbkdf2_hmac("sha256", senha.encode(), salt, ITERACOES)


conexao = sqlite3.connect(":memory:")
conexao.execute("CREATE TABLE usuarios (usuario TEXT, salt BLOB, senha_hash BLOB)")
for usuario, senha in [("admin", "senha_ficticia_123"), ("aluno", "outra_senha_ficticia")]:
    salt = os.urandom(16)
    conexao.execute(
        "INSERT INTO usuarios VALUES (?, ?, ?)",
        (usuario, salt, gerar_hash(senha, salt)),
    )


def login(usuario: str, senha: str) -> bool:
    # CORRIGIDO: parâmetros separados do comando SQL.
    linha = conexao.execute(
        "SELECT salt, senha_hash FROM usuarios WHERE usuario = ?",
        (usuario,),
    ).fetchone()
    if linha is None:
        return False
    salt, senha_hash = linha
    return hmac.compare_digest(gerar_hash(senha, salt), senha_hash)


if __name__ == "__main__":
    print("Login correto:", login("admin", "senha_ficticia_123"))
    print("Senha errada:", login("admin", "errada"))
    # A mesma entrada maliciosa do laboratório agora é só um nome de usuário
    # que não existe: a falha foi mitigada.
    print("SQL Injection (lab):", login("admin' --", "qualquer"))
