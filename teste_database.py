from database.db import criar_tabelas, DB_PATH

criar_tabelas()

print("=== SENTINEL LINUX ===")
print("Banco de dados criado com sucesso!")
print(f"Localização: {DB_PATH}")

