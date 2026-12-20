"""Login VULNERAVEL a SQL Injection - apenas para estudo em laboratorio."""
import sqlite3


def login(usuario: str, senha: str) -> bool:
    conexao = sqlite3.connect("laboratorio.db")
    cursor = conexao.cursor()
    # ERRADO: monta o SQL juntando o que a pessoa digitou.
    consulta = f"SELECT * FROM usuarios WHERE nome = '{usuario}' AND senha = '{senha}'"
    cursor.execute(consulta)
    return cursor.fetchone() is not None
