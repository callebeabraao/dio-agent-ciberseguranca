#!/usr/bin/env python3
"""
Login VULNERÁVEL a SQL Injection — apenas para laboratório educacional.

A falha: a consulta SQL é montada concatenando o que a pessoa digitou.
Quem digita algo como  ' OR '1'='1  altera a lógica da consulta e pode
entrar sem saber a senha.

Nunca use este padrão em código real. Veja app_corrigido.py.
"""

import sqlite3

conexao = sqlite3.connect(":memory:")
conexao.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
conexao.execute("INSERT INTO usuarios VALUES ('admin', 'senha_ficticia_123')")
conexao.execute("INSERT INTO usuarios VALUES ('aluno', 'outra_senha_ficticia')")


def login(usuario: str, senha: str) -> bool:
    # VULNERÁVEL: entrada do usuário concatenada direto no SQL.
    consulta = (
        f"SELECT * FROM usuarios "
        f"WHERE usuario = '{usuario}' AND senha = '{senha}'"
    )
    print(f"[debug] SQL executado: {consulta}")
    return conexao.execute(consulta).fetchone() is not None


if __name__ == "__main__":
    print("Login correto:", login("admin", "senha_ficticia_123"))
    print("Senha errada:", login("admin", "errada"))
    # Demonstração da falha em laboratório: a entrada altera a consulta.
    print("SQL Injection (lab):", login("admin' --", "qualquer"))
