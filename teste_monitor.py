# Importa as funções de monitoramento do arquivo core/monitor.py
from core.monitor import get_cpu_usage, get_memory_usage, get_disk_usage
# Exibe o nome do programa
print("=== SENTINEL LINUX ===")

# Executa a função de monitoramento da CPU e armazena o resultado
cpu = get_cpu_usage()

# Executa a função de monitoramento da RAM e armazena o dicionário retornado
memory = get_memory_usage()

# Exibe a porcentagem de utilização da CPU
print(f"\nCPU: {cpu}%")

# Exibe o título da seção de memória RAM
print("\nMemória RAM:")

# Acessa as chaves do dicionário memory e exibe seus valores
print(f"Total: {memory['total']} GB") #memory.total é memoria RAm total
print(f"Utilizada: {memory['used']} GB") #memory.used é memoria utilizada
print(f"Disponível: {memory['available']} GB")  #memory.available é memoria disponivel
print(f"Uso: {memory['percent']}%") #memory.percent é porcentagem de utilização da memoria ram

#Coleta de informações do disco
disk = get_disk_usage()

print("\nArmazenamneto:")
print(f"Total: {disk['total']} GB")
print(f"UTilizando: {disk['used']} GB")
print(f"Disponivel: {disk['free']} GB")
print(f"Uso: {disk['percent']}%")