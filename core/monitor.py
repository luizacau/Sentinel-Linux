import time 
import psutil 


def get_cpu_usage():
    """Retorna a utilização atual da CPU em porcentagem."""
    return psutil.cpu_percent(interval=1)


def get_memory_usage():
    """Retorna informações sobre a memória RAM."""
    memory = psutil.virtual_memory()

    return {        
        "total": round(memory.total / (1024 ** 3), 2),
        "used": round(memory.used / (1024 ** 3), 2), 
        "available": round(memory.available / (1024 ** 3), 2),
        "percent": memory.percent 
    }


def get_disk_usage():
    """Retorna informações sobre o espaço em disco."""
    
    disk = psutil.disk_usage('/') 
    return {
        "total": round(disk.total / (1024 ** 3), 2), 
        "used": round(disk.used / (1024 ** 3), 2), 
        "free": round(disk.free / (1024 ** 3), 2),
        "percent": disk.percent
    }

def get_network_usage():
    """Retorna o total de dados enviados e recebidos pela rede."""

    network = psutil.net_io_counters()

    return {
        "bytes_sent": round(network.bytes_sent / (1024 ** 2), 2),
        "bytes_recv": round(network.bytes_recv / (1024 ** 2), 2)    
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
