from core.monitor import get_network_usage

rede = get_network_usage()

print("=== SENTINEL LINUX - REDE ===")
print(f"Dads enviados: {rede['bytes_sent']} MB")
print(f"Dados recebidos: {rede['bytes_recv']} MB")