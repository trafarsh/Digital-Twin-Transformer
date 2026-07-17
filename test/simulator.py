import time
import threading
import argparse
from flask import Flask, jsonify
from flask_cors import CORS
from rich.live import Live
from rich.table import Table
import logging

from config import ConfigManager
from transformer import Transformer
from api_client import APIClient
from utils import setup_logger, DataLogger

app = Flask(__name__)
CORS(app)
transformers = {}
logger = setup_logger("Simulator")

@app.route('/api/transformers', methods=['GET'])
def get_transformers():
    payloads = [t.latest_payload for t in transformers.values() if hasattr(t, 'latest_payload')]
    return jsonify(payloads), 200

@app.route('/fault/<transformer_id>/<fault_mode>', methods=['POST', 'GET'])
def set_fault(transformer_id, fault_mode):
    if transformer_id in transformers:
        transformers[transformer_id].fault_engine.set_fault(fault_mode)
        return {"status": "success", "message": f"Set fault {fault_mode} on {transformer_id}"}, 200
    return {"status": "error", "message": "Transformer not found"}, 404

def run_server():
    log = logging.getLogger('werkzeug')
    log.setLevel(logging.ERROR)
    app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)

def generate_table(transformers_dict):
    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("Transformer")
    table.add_column("Voltage (V)")
    table.add_column("Current (A)")
    table.add_column("Temperature (°C)")
    table.add_column("Vibration (g)")
    table.add_column("Health (%)")
    table.add_column("Status")
    table.add_column("Fault Mode")

    for tid, t in transformers_dict.items():
        payload = t.latest_payload if hasattr(t, 'latest_payload') else None
        if not payload:
            continue
            
        v = payload.get("voltage", "N/A")
        i = payload.get("current", "N/A")
        temp = payload.get("temperature", "N/A")
        vib = payload.get("vibration", "N/A")
        health = payload.get("healthScore", "N/A")
        status = payload.get("status", "Unknown")
        fault = payload.get("faultMode", "None")

        status_color = "green" if status in ["Excellent", "Good"] else "yellow" if status == "Warning" else "red"
        
        table.add_row(
            tid,
            f"{v}",
            f"{i}",
            f"{temp}",
            f"{vib}",
            f"{health}",
            f"[{status_color}]{status}[/{status_color}]",
            f"{fault}"
        )
    return table

class Simulator:
    def __init__(self, config_path: str):
        self.config = ConfigManager.load(config_path)
        self.api = APIClient(self.config.api_url)
        self.data_logger = DataLogger()
        self.running = False
        
        global transformers
        for i in range(self.config.number_of_transformers):
            tid = f"TR-{str(i+1).zfill(3)}"
            transformers[tid] = Transformer(tid, self.config)

    def start(self, default_fault=None):
        self.running = True
        logger.info("Starting simulator")
        
        if default_fault:
            for t in transformers.values():
                t.fault_engine.set_fault(default_fault)

        server_thread = threading.Thread(target=run_server, daemon=True)
        server_thread.start()

        try:
            with Live(generate_table(transformers), refresh_per_second=2) as live:
                while self.running:
                    for t in transformers.values():
                        if t.fault_engine.get_fault() == "Communication Delay" and time.time() % 3 > 1.5:
                            continue 
                        
                        payload = t.generate_payload()
                        t.latest_payload = payload
                        
                        self.data_logger.log_json(payload)
                        self.data_logger.log_csv(payload)
                        
                        threading.Thread(target=self.api.send_data, args=(payload,), daemon=True).start()
                    
                    live.update(generate_table(transformers))
                    time.sleep(self.config.interval)
        except KeyboardInterrupt:
            self.stop()

    def stop(self):
        self.running = False
        logger.info("Stopping simulator gracefully.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="GridSense Transformer Simulator")
    parser.add_argument("--config", default="config.json", help="Path to config file")
    parser.add_argument("--fault", default=None, help="Initial fault mode for all transformers")
    args = parser.parse_args()

    sim = Simulator(args.config)
    sim.start(args.fault)
