
let graficoCPU = null;
let graficoRAM = null;


// ATUALIZA OS INDICADORES DO DASHBOARD
async function atualizarDashboard() {
    try {
        const resposta = await fetch("/api/status");

        if (!resposta.ok) {
            throw new Error("Erro ao consultar a API");
        }

        const dados = await resposta.json();

        const cpu = Number(dados.cpu);
        const ram = Number(dados.memoria.percent);
        const disco = Number(dados.disco.percent);

        document.getElementById("cpu").textContent = cpu.toFixed(1) + "%";
        document.getElementById("ram").textContent = ram.toFixed(1) + "%";
        document.getElementById("disco").textContent = disco.toFixed(1) + "%";

        document.getElementById("rede").textContent =
            "↓ " + dados.velocidade_rede.download +
            " MB/s | ↑ " + dados.velocidade_rede.upload + " MB/s";

        document.getElementById("cpu-bar").style.width = cpu + "%";
        document.getElementById("ram-bar").style.width = ram + "%";
        document.getElementById("disco-bar").style.width = disco + "%";

    } catch (erro) {
        console.error("Erro ao atualizar dashboard:", erro);
    }
}


// ATUALIZA OS GRÁFICOS HISTÓRICOS
async function atualizarGraficos() {
    try {
        const resposta = await fetch("/api/historico");

        if (!resposta.ok) {
            throw new Error("Erro ao consultar histórico");
        }

        const historico = await resposta.json();

        historico.reverse();

        const horarios = historico.map(registro =>
            registro.data_hora.split(" ")[1]
        );

        const valoresCPU = historico.map(registro => registro.cpu);
        const valoresRAM = historico.map(registro => registro.memoria);

        if (graficoCPU === null) {
            graficoCPU = new Chart(
                document.getElementById("graficoCPU"),
                {
                    type: "line",
                    data: {
                        labels: horarios,
                        datasets: [{
                            label: "CPU (%)",
                            data: valoresCPU,
                            borderColor: "#38bdf8",
                            backgroundColor: "rgba(56, 189, 248, 0.2)",
                            fill: true,
                            tension: 0.3
                        }]
                    },
                    options: {
                        responsive: true,
                        scales: {
                            y: {
                                beginAtZero: true,
                                max: 100
                            }
                        }
                    }
                }
            );
        } else {
            graficoCPU.data.labels = horarios;
            graficoCPU.data.datasets[0].data = valoresCPU;
            graficoCPU.update();
        }

        if (graficoRAM === null) {
            graficoRAM = new Chart(
                document.getElementById("graficoRAM"),
                {
                    type: "line",
                    data: {
                        labels: horarios,
                        datasets: [{
                            label: "RAM (%)",
                            data: valoresRAM,
                            borderColor: "#a78bfa",
                            backgroundColor: "rgba(167, 139, 250, 0.2)",
                            fill: true,
                            tension: 0.3
                        }]
                    },
                    options: {
                        responsive: true,
                        scales: {
                            y: {
                                beginAtZero: true,
                                max: 100
                            }
                        }
                    }
                }
            );
        } else {
            graficoRAM.data.labels = horarios;
            graficoRAM.data.datasets[0].data = valoresRAM;
            graficoRAM.update();
        }

    } catch (erro) {
        console.error("Erro ao atualizar gráficos:", erro);
    }
}


// ATUALIZA A TABELA DE PROCESSOS
async function atualizarProcessos() {
    try {
        const resposta = await fetch("/api/processos");

        if (!resposta.ok) {
            throw new Error("Erro ao consultar processos");
        }

        const processos = await resposta.json();

        const tabela = document.getElementById("lista-processos");
        tabela.innerHTML = "";

        processos.forEach(processo => {
            const linha = document.createElement("tr");

            const valores = [
                processo.name ?? "Desconhecido",
                processo.pid,
                `${(processo.cpu_percent ?? 0).toFixed(1)}%`,
                `${(processo.memory_percent ?? 0).toFixed(2)}%`
            ];

            valores.forEach(valor => {
                const celula = document.createElement("td");
                celula.textContent = valor;
                linha.appendChild(celula);
            });

            tabela.appendChild(linha);
        });

    } catch (erro) {
        console.error("Erro ao atualizar processos:", erro);
    }
}


// INICIALIZAÇÃO
atualizarDashboard();
atualizarGraficos();
atualizarProcessos();


// ATUALIZAÇÃO AUTOMÁTICA
setInterval(atualizarDashboard, 5000);
setInterval(atualizarGraficos, 10000);
setInterval(atualizarProcessos, 10000);
