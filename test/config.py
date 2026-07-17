import json
from dataclasses import dataclass
from typing import Dict, Any

@dataclass
class ConfigManager:
    api_url: str
    interval: float
    number_of_transformers: int
    fault_probability: float
    sensor_ranges: Dict[str, Dict[str, float]]
    weights: Dict[str, float]

    @classmethod
    def load(cls, path: str = "config.json") -> "ConfigManager":
        with open(path, 'r') as f:
            data = json.load(f)
        return cls(
            api_url=data.get("api_url", "http://localhost:5000/api/sensor-data"),
            interval=data.get("interval", 1.0),
            number_of_transformers=data.get("number_of_transformers", 5),
            fault_probability=data.get("fault_probability", 0.0),
            sensor_ranges=data.get("sensor_ranges", {}),
            weights=data.get("weights", {})
        )
