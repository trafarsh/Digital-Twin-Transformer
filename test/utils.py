import logging
from datetime import datetime, timezone
import csv
import json
import os

def get_iso_timestamp() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")

def setup_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    
    if not os.path.exists("logs"):
        os.makedirs("logs")
        
    fh = logging.FileHandler(f"logs/{name}.log")
    fh.setLevel(logging.DEBUG)
    
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    fh.setFormatter(formatter)
    
    logger.addHandler(fh)
    return logger

class DataLogger:
    def __init__(self, filename="logs/sensor_data"):
        self.filename = filename
        if not os.path.exists("logs"):
            os.makedirs("logs")

    def log_csv(self, data: dict):
        file_exists = os.path.isfile(f"{self.filename}.csv")
        with open(f"{self.filename}.csv", 'a', newline='') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=data.keys())
            if not file_exists:
                writer.writeheader()
            writer.writerow(data)

    def log_json(self, data: dict):
        with open(f"{self.filename}.jsonl", 'a') as jsonfile:
            jsonfile.write(json.dumps(data) + "\n")
