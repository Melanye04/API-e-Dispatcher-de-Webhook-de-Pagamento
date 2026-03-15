import sqlite3
import os

# Pega o caminho exato de onde o script está
diretorio_atual = os.path.dirname(os.path.abspath(__file__))
caminho_banco = os.path.join(diretorio_atual, "payments.db")

conn = sqlite3.connect(caminho_banco)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tx_id TEXT UNIQUE NOT NULL,
    valor REAL NOT NULL,
    status TEXT NOT NULL
);
""")

conn.commit()
conn.close()

print(f"Arquivo criado em: {caminho_banco}")
