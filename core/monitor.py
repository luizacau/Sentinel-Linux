import time # importa a biblioteca responsavel por medir o tempo
import psutil # importa a biblioteca responsavel por monitorar o sistema operacional


# Função que verifica o uso da CPU e retorna a porcentagem de utilização
def get_cpu_usage():
    """Retorna a utilização atual da CPU em porcentagem."""
    return psutil.cpu_percent(interval=1)

# Função que coleta informações da memória RAM 
def get_memory_usage():
    """Retorna informações sobre a memória RAM."""
    memory = psutil.virtual_memory()
# retorna um dicionario com os dados relevantes
    return {        
        "total": round(memory.total / (1024 ** 3), 2), #memory.total é memoria RAm total
        "used": round(memory.used / (1024 ** 3), 2), #memory.used é memoria utilizada
        "available": round(memory.available / (1024 ** 3), 2), #memory.available é memoria disponivel
        "percent": memory.percent #memory.percent é porcentagem de utilização da memoria ram
    }

#Função que coleta informações sobre o armazenamento
def get_disk_usage():
    """Retorna informações sobre o espaço em disco."""
    
    disk = psutil.disk_usage('/') #consulta o armazenamento da partição raiz.
    return {
        "total": round(disk.total / (1024 ** 3), 2), #capacidade total.
        "used": round(disk.used / (1024 ** 3), 2), #espaço ocupado.
        "free": round(disk.free / (1024 ** 3), 2), #espaço livre.
        "percent": disk.percent #porcentagem utilizada.
    }

def get_network_usage():
    """Retorna o total de dados enviados e recebidos pela rede."""

    network = psutil.net_io_counters()

    return {
        "bytes_sent": round(network.bytes_sent / (1024 ** 2), 2), #quantidade total de dados enviados.
        "bytes_recv": round(network.bytes_recv / (1024 ** 2), 2) #quantidade total de dados recebidos.    
    }

def get_network_speed(interval=1):
    """Calcula a velocidade de download e upload em MB/s."""


    inicio = psutil.net_io_counters()
    time.sleep(interval)
    fim = psutil.net_io_counters()

    download = (fim.bytes_recv - inicio.bytes_recv) / (1024 ** 2)
    upload = (fim.bytes_sent - inicio.bytes_sent) / (1024 ** 2)

    return {
        "download": round(download / interval, 2),
        "upload": round(upload / interval, 2)
    }