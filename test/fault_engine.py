import random
from typing import Optional

class FaultEngine:
    VALID_FAULTS = [
        "Normal", "Overheating", "Overload", "Voltage Drop", 
        "Voltage Spike", "Cooling Failure", "Mechanical Fault", 
        "Sensor Failure", "Communication Delay", "Rapid Load Change", 
        "Combined Fault"
    ]

    def __init__(self, probability: float):
        self.probability = probability
        self.current_fault = "Normal"

    def set_fault(self, fault_type: str):
        if fault_type in self.VALID_FAULTS:
            self.current_fault = fault_type

    def get_fault(self) -> str:
        return self.current_fault

    def apply_faults(self, transformer_state: dict):
        fault = self.current_fault
        
        if fault == "Normal":
            pass
        elif fault == "Overheating" or fault == "Cooling Failure":
            transformer_state['target_temp'] = min(120, transformer_state['target_temp'] + 5)
        elif fault == "Overload":
            transformer_state['load_percent'] = 130
            transformer_state['target_current'] = 140
        elif fault == "Voltage Drop":
            transformer_state['target_voltage'] = random.uniform(200, 215)
        elif fault == "Voltage Spike":
            transformer_state['target_voltage'] = random.uniform(240, 260)
        elif fault == "Mechanical Fault":
            transformer_state['target_vibration'] = random.uniform(1.0, 2.5)
        elif fault == "Rapid Load Change":
            if random.random() < 0.2:
                transformer_state['load_percent'] = random.choice([20, 110])
                transformer_state['target_current'] = transformer_state['load_percent'] * 1.2
        elif fault == "Combined Fault":
            transformer_state['load_percent'] = 125
            transformer_state['target_current'] = 130
            transformer_state['target_temp'] = 95
            transformer_state['target_vibration'] = 1.5

        if fault == "Sensor Failure":
            if random.random() < 0.1:
                transformer_state['sensor_override'] = None

