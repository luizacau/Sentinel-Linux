from core.processes import get_processes
from flask import Flask, jsonify, render_template

from core.monitor import (
    get_cpu_usage,
    get_memory_usage,
    get_disk_usage,
    get_network_usage,
    get_network_speed
)

from database.db import buscar_historico


app = Flask(
    __name__,
    template_folder="web",
    static_folder="static"
)


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/api/status", methods=["GET"])
def status():

    cpu = get_cpu_usage()
    memoria = get_memory_usage()
    disco = get_disk_usage()
    rede = get_network_usage()
    velocidade = get_network_speed(interval=1)

    return jsonify({
        "projeto": "Sentinel Linux",
        "status": "online",
        "versao": "1.0",
        "cpu": cpu,
        "memoria": memoria,
        "disco": disco,
        "rede": rede,
        "velocidade_rede": velocidade
    })


@app.route("/api/historico", methods=["GET"])
def historico():

    registros = buscar_historico()

    dados = []

    for registro in registros:
        dados.append({
            "id": registro[0],
            "cpu": registro[1],
            "memoria": registro[2],
            "disco": registro[3],
            "download": registro[4],
            "upload": registro[5],
            "data_hora": registro[6]
        })

    return jsonify(dados)

@app.route("/api/processos", methods=["GET"])
def processos():

    lista = get_processes()

    lista.sort(
        key=lambda processo: processo["memory_percent"] or 0,
        reverse=True
    )

    return jsonify(lista[:10])
if __name__ == "__main__":
    app.run(debug=True)
