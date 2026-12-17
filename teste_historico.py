
from database.db import buscar_historico

historico = buscar_historico()

print("=== HISTORICO SENTINEL LINUX ===")

for registro in historico:
    print(f"ID: {registro[0]}")
    print(f"CPU: {registro[1]}%")
    print(f"RAM: {registro[2]}%")
    print(f"Disco: {registro[3]}%")
    print(f"Download: {registro[4]} MB/s")
    print(f"Upload: {registro[5]} MB/s")
    print(f"Data: {registro[6]}")
    print("-" * 35)
