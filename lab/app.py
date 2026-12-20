"""
app.py — Exemplo DELIBERADAMENTE vulnerável para fins didáticos.

Objetivo: servir de alvo de análise para a skill `vulnerability-analysis`
do agente GaiaAI. Contém uma falha clássica de SQL Injection (CWE-89)
no fluxo de login, construída por concatenação direta de string.

NÃO use este padrão em código real. Use apenas em ambiente de laboratório
próprio, nunca contra sistemas de terceiros.
"""

import sqlite3


def preparar_banco_de_teste(caminho_db="usuarios_teste.db"):
    """Cria um banco SQLite local de teste com um usuário de exemplo."""
    conexao = sqlite3.connect(caminho_db)
    cursor = conexao.cursor()
    cursor.execute(
        "CREATE TABLE IF NOT EXISTS usuarios (username TEXT, password TEXT)"
    )
    cursor.execute(
        "INSERT INTO usuarios (username, password) VALUES (?, ?)",
        ("admin", "senha_super_secreta"),
    )
    conexao.commit()
    conexao.close()


def login(username: str, password: str, caminho_db="usuarios_teste.db") -> bool:
    """
    Função de login VULNERÁVEL: monta a consulta SQL concatenando
    diretamente o que a pessoa digitou.

    O banco de dados não sabe diferenciar "dado" de "comando" — tudo que
    está dentro da string SQL é interpretado como parte da instrução a
    executar. Se o valor digitado contiver uma sintaxe SQL válida, o
    banco a executa como parte do comando, não como um simples valor.

    Exemplo de exploração (apenas em laboratório próprio):
        username = "admin' --"
        password = "qualquer_coisa"
    O "--" comenta o restante da consulta, contornando a checagem de senha
    (authentication bypass).
    """
    conexao = sqlite3.connect(caminho_db)
    cursor = conexao.cursor()

    consulta = (
        f"SELECT * FROM usuarios WHERE username = '{username}' "
        f"AND password = '{password}'"
    )
    cursor.execute(consulta)
    resultado = cursor.fetchone()
    conexao.close()

    return resultado is not None


if __name__ == "__main__":
    preparar_banco_de_teste()
    print(login("admin", "senha_super_secreta"))  # True — login legítimo
