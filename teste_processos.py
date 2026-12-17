
from core.processes import get_processes

processos = get_processes()

print("=== SENTINEL LINUX ===")
print("PROCESSOS EM EXECUÇÃO:\n")

for processo in processos[:10]:
    print(f"PID: {processo['pid']}")
    print(f"Nome: {processo['name']}")
    print(f"CPU: {processo['cpu_percent']}%")
    print(f"Memória: {processo['memory_percent']:.2f}%")
    print("-" * 30)
