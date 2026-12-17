# Sentinel Linux

**Linux system monitoring and diagnostics tool developed in Python.**

Sentinel Linux is a project that allows users to monitor system information in real time through a web dashboard, using data collection with Psutil, an API developed with Flask, and historical data storage with SQLite.

## Features

- CPU usage monitoring.
- RAM usage monitoring.
- Disk storage monitoring.
- Network traffic monitoring.
- Download and upload speed measurement.
- Running process listing.
- Monitoring history stored in SQLite.
- Web dashboard with dynamic charts.
- REST API for retrieving system information.

## Technologies Used

- Python
- Flask
- Psutil
- SQLite
- HTML5
- CSS3
- JavaScript
- Chart.js

## Project Structure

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

## Installation

Clone the repository:

```bash
git clone https://github.com/luizacau/Sentinel-Linux.git
cd Sentinel-Linux
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Start the data collector in a terminal:

```bash
python coletor.py
```

In another terminal, activate the virtual environment and run:

```bash
python app.py
```

Access the dashboard through your browser:

```text
http://127.0.0.1:5000
```

## API

| Endpoint | Description |
|---|---|
| `/api/status` | Current system information |
| `/api/historico` | Monitoring history |
| `/api/processos` | Running processes |

## Tests

The project includes test scripts to verify:

- System monitoring.
- Integration between modules.
- Historical data storage and retrieval.
- Process listing.
- Network statistics and speed.
- Database creation.

Run the tests individually using Python. Example:

```bash
python teste_monitor.py
```

## Objective

Sentinel Linux was developed as a learning project in the field of Information Systems, with the goal of applying knowledge of Python, system monitoring, web development, APIs, and databases.

## Author

**Luiza Cau**

GitHub: [@luizacau](https://github.com/luizacau)
