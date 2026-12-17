from core.monitor import (
    get_cpu_usage,
    get_memory_usage,
    get_disk_usage
)

from database.db import criar_tabelas, salvar_monitoramento

cpu = get_cpu_usage()
memoria = get_memory_usage()
disco = get_disk_usage()

criar_tabelas()

salvar_monitoramento(
    cpu,
    memoria["percent"],
    disco["percent"]
)

print("=== SENTINEL LINUX ===")
print("Monitoramento registrado com sucesso!")
print(f"CPU: {cpu}%")
print(f"RAM: {memoria['percent']}%")
print(f"Disco: {disco['percent']}%")