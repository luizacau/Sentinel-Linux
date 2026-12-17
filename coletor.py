
import time

from core.monitor import (
    get_cpu_usage,
    get_memory_usage,
    get_disk_usage,
    get_network_speed
)

from database.db import criar_tabelas, salvar_monitoramento


def iniciar_coleta():
    criar_tabelas()

    print("=== SENTINEL LINUX ===")
    print("Monitoramento automático iniciado.")
    print("Pressione CTRL + C para encerrar.\n")

    try:
        while True:
            cpu = get_cpu_usage()
            memoria = get_memory_usage()
            disco = get_disk_usage()
            rede = get_network_speed(interval=1)

            salvar_monitoramento(
                cpu,
                memoria["percent"],
                disco["percent"],
                rede["download"],
                rede["upload"]
            )

            print(f"CPU: {cpu}%")
            print(f"RAM: {memoria['percent']}%")
            print(f"Disco: {disco['percent']}%")
            print(f"Download: {rede['download']} MB/s")
            print(f"Upload: {rede['upload']} MB/s")
            print("-" * 35)

            time.sleep(5)

    except KeyboardInterrupt:
        print("\nMonitoramento encerrado.")


if __name__ == "__main__":
    iniciar_coleta()
