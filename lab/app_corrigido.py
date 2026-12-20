"""
app_corrigido.py — Versão corrigida de app.py.

A correção substitui a montagem manual da string SQL por uma CONSULTA
PARAMETRIZADA (prepared statement): em vez de inserir o valor digitado
diretamente no texto do comando, usam-se marcadores (`?`) como espaços
reservados, e os valores são passados separadamente à biblioteca do banco.

Com essa abordagem, o banco de dados sabe, de forma inequívoca, que
aquilo que entra nos marcadores é SEMPRE dado, nunca parte do comando —
mesmo que o valor digitado contenha uma sintaxe SQL válida, ele é tratado
como texto literal. Isso elimina a CLASSE INTEIRA da vulnerabilidade
(CWE-89 / SQL Injection), não apenas o caso específico testado.
"""

import sqlite3


def preparar_banco_de_teste(caminho_db="usuarios_teste.db"):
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
    """Função de login CORRIGIDA: consulta parametrizada (prepared statement)."""
    conexao = sqlite3.connect(caminho_db)
    cursor = conexao.cursor()

    cursor.execute(
        "SELECT * FROM usuarios WHERE username = ? AND password = ?",
        (username, password),
    )
    resultado = cursor.fetchone()
    conexao.close()

    return resultado is not None


if __name__ == "__main__":
    preparar_banco_de_teste()

    # Login legítimo
    print(login("admin", "senha_super_secreta"))  # True

    # Tentativa de exploração que funcionava na versão vulnerável
    # agora falha corretamente:
    print(login("admin' --", "qualquer_coisa"))  # False
