from core.monitor import get_network_speed

velocidade = get_network_speed(interval=3)

print("=== SENTINEL LINUX - VELOCIDADE DE REDE ===")
print(f"Download: {velocidade['download']} MB/s")
print(f"Upload: {velocidade['upload']} MB/s")
