"""Login corrigido com consulta parametrizada."""
import sqlite3


def login(usuario: str, senha: str) -> bool:
    conexao = sqlite3.connect("laboratorio.db")
    cursor = conexao.cursor()
    # CERTO: o banco separa o comando dos dados digitados.
    consulta = "SELECT * FROM usuarios WHERE nome = ? AND senha = ?"
    cursor.execute(consulta, (usuario, senha))
    return cursor.fetchone() is not None
