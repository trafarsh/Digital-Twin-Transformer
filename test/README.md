# GridSense – Digital Transformer Twin Simulator

A production-quality Python simulator that generates realistic electrical data behaving like an actual distribution transformer.

## Features
- **Physics-Inspired**: Natural fluctuations, gradual transitions (temperature rise, voltage sag).
- **Fault Scenarios**: Overheating, Overload, Voltage Drop, Sensor Failures, etc.
- **REST API**: Post data to a backend via HTTP.
- **Control API**: Change fault modes via HTTP requests.
- **Visual Dashboard**: Live terminal UI using `rich`.
- **Logging**: JSON logging and CSV logging.

## Installation

```bash
pip install -r requirements.txt
```

## Running

```bash
python simulator.py
```

Apply an initial fault via command line:
```bash
python simulator.py --fault Overload
```

## REST Controls

Change fault mode of a transformer on the fly:
```bash
curl -X POST http://localhost:5000/fault/TR-001/Overheating
```
