
from core.monitor import get_cpu_usage, get_memory_usage, get_disk_usage

print("=== SENTINEL LINUX ===")


cpu = get_cpu_usage()


memory = get_memory_usage()


print(f"\nCPU: {cpu}%")


print("\nMemória RAM:")


print(f"Total: {memory['total']} GB") 
print(f"Utilizada: {memory['used']} GB") 
print(f"Disponível: {memory['available']} GB")  
print(f"Uso: {memory['percent']}%")

disk = get_disk_usage()

print("\nArmazenamneto:")
print(f"Total: {disk['total']} GB")
print(f"UTilizando: {disk['used']} GB")
print(f"Disponivel: {disk['free']} GB")
print(f"Uso: {disk['percent']}%")
