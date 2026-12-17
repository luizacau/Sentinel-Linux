# Sentinel Linux

**Ferramenta de monitoramento e diagnóstico de sistemas Linux desenvolvida em Python.**

O Sentinel Linux é um projeto que permite acompanhar informações do sistema em tempo real por meio de um dashboard web, utilizando coleta de dados com Psutil, uma API desenvolvida com Flask e armazenamento histórico em SQLite.

## Funcionalidades

- Monitoramento do uso de CPU.
- Monitoramento de memória RAM.
- Monitoramento do armazenamento em disco.
- Monitoramento de tráfego de rede.
- Medição de velocidade de download e upload.
- Listagem dos processos em execução.
- Histórico de monitoramento armazenado em SQLite.
- Dashboard web com gráficos dinâmicos.
- API REST para consulta das informações do sistema.

## Tecnologias utilizadas

- Python
- Flask
- Psutil
- SQLite
- HTML5
- CSS3
- JavaScript
- Chart.js

## Estrutura do projeto

```text
sentinel-linux/
├── app.py
├── coletor.py
├── atualizar_banco.py
├── core/
├── database/
├── static/
├── web/
├── requirements.txt
├── README.md
└── teste_*.py
```

## Instalação

Clone o repositório:

```bash
git clone https://github.com/luizacau/Sentinel-Linux.git
cd Sentinel-Linux
```

Crie um ambiente virtual:

```bash
python3 -m venv .venv
```

Ative o ambiente virtual:

```bash
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

## Execução

Inicie o coletor de dados em um terminal:

```bash
python coletor.py
```

Em outro terminal, ative o ambiente virtual e execute:

```bash
python app.py
```

Acesse o dashboard pelo navegador:

```text
http://127.0.0.1:5000
```

## API

| Endpoint | Descrição |
|---|---|
| `/api/status` | Informações atuais do sistema |
| `/api/historico` | Histórico de monitoramento |
| `/api/processos` | Processos em execução |

## Testes

O projeto possui scripts de teste para verificar:

- Monitoramento do sistema.
- Integração entre os módulos.
- Armazenamento e consulta do histórico.
- Listagem de processos.
- Estatísticas e velocidade de rede.
- Criação do banco de dados.

Execute os testes individualmente com Python. Exemplo:

```bash
python teste_monitor.py
```

## Objetivo

O Sentinel Linux foi desenvolvido como projeto de estudo na área de Sistemas de Informação, com o objetivo de aplicar conhecimentos de Python, monitoramento de sistemas, desenvolvimento web, APIs e bancos de dados.

## Autor

**Luiza Cau**

GitHub: [@luizacau](https://github.com/luizacau)
