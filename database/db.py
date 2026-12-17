import sqlite3
from pathlib import Path


DB_PATH = Path(__file__).parent / "sentinel.db"


def conectar():
    conexao = sqlite3.connect(DB_PATH)
    return conexao


def criar_tabelas():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS monitoramento (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cpu REAL,
            memoria REAL,
            disco REAL,
            download REAL DEFAULT 0,
            upload REAL DEFAULT 0,
            data_hora TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

#Verifica quais colunas já existem
    cursor.execute("PRAGMA table_info(monitoramento)")
    colunas = [coluna[1] for coluna in cursor.fetchall()]

# Adiciona download caso ainda não exista
    if "download" not in colunas:
        cursor.execute(
            "ALTER TABLE MONITORAMENTO ADD COLUMN download REAL DEFAULT 0"
        )

#Adiciona upload caso ainda não exista
    if "upload" not in colunas:
        cursor.execute(
            "ALTER TABLE monitoramento ADD COLUMN upload REAL DEFAULT 0"
        )
    conexao.commit()
    conexao.close()

def salvar_monitoramento(cpu, memoria, disco, download=0, upload=0):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        INSERT INTO monitoramento (cpu, memoria, disco, download, upload)
        VALUES (?, ?, ?, ?, ?)
    """, (cpu, memoria, disco, download, upload))

    conexao.commit()
    conexao.close()


def buscar_historico():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT id, cpu, memoria, disco, download, upload, data_hora
        FROM monitoramento
        ORDER BY id DESC
        LIMIT 10
    """)

    registros = cursor.fetchall()
    conexao.close()

    return registros
