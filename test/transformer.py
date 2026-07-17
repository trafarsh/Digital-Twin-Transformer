import random
from sensors import ACS712CurrentSensor, ZMPT101BVoltageSensor, DS18B20TemperatureSensor, MPU6050VibrationSensor
from health_engine import HealthEngine
from fault_engine import FaultEngine
from utils import get_iso_timestamp

class Transformer:
    def __init__(self, tid: str, config):
        self.id = tid
        self.health_engine = HealthEngine(config.weights)
        self.fault_engine = FaultEngine(config.fault_probability)
        
        self.state = random.randint(1, 4)
        self.load_percent = self._get_base_load(self.state)
        
        self.target_current = self.load_percent * 1.0
        self.target_voltage = 230.0
        self.target_temp = 35.0 + (self.load_percent * 0.3)
        self.target_vibration = 0.2 + (self.load_percent * 0.002)

        self.current_sensor = ACS712CurrentSensor("Current", 0, 150)
        self.voltage_sensor = ZMPT101BVoltageSensor("Voltage", 0, 300)
        self.temp_sensor = DS18B20TemperatureSensor("Temp", -20, 150)
        self.vibration_sensor = MPU6050VibrationSensor("Vibration", 0, 5)

        self.current_sensor.current_value = self.target_current
        self.voltage_sensor.current_value = self.target_voltage
        self.temp_sensor.current_value = self.target_temp
        self.vibration_sensor.current_value = self.target_vibration

        self.frequency = 50.0
        self.power_factor = 0.95
        self.oil_health = random.uniform(85, 100)
        self.humidity = random.uniform(40, 60)

    def _get_base_load(self, state: int) -> float:
        if state == 1: return random.uniform(5, 25)
        if state == 2: return random.uniform(25, 60)
        if state == 3: return random.uniform(60, 90)
        if state == 4: return random.uniform(90, 110)
        return random.uniform(115, 130)

    def update_physics(self):
        if random.random() < 0.05 and self.fault_engine.get_fault() == "Normal":
            self.state = max(1, min(4, self.state + random.choice([-1, 0, 1])))
            self.load_percent = self._get_base_load(self.state)

        self.target_current = self.load_percent * 1.0
        self.target_temp = 35.0 + (self.load_percent * 0.4)
        self.target_vibration = 0.15 + (self.load_percent * 0.003)
        self.target_voltage = 230.0 - (self.load_percent * 0.05)

        state_dict = {
            'target_current': self.target_current,
            'target_temp': self.target_temp,
            'target_vibration': self.target_vibration,
            'target_voltage': self.target_voltage,
            'load_percent': self.load_percent,
            'sensor_override': "active"
        }
        
        self.fault_engine.apply_faults(state_dict)

        self.target_current = state_dict['target_current']
        self.target_temp = state_dict['target_temp']
        self.target_vibration = state_dict['target_vibration']
        self.target_voltage = state_dict['target_voltage']
        self.load_percent = state_dict['load_percent']
        sensor_override = state_dict['sensor_override']

        self.current_sensor.current_value += (self.target_current - self.current_sensor.current_value) * 0.2
        self.temp_sensor.current_value += (self.target_temp - self.temp_sensor.current_value) * 0.05
        self.vibration_sensor.current_value += (self.target_vibration - self.vibration_sensor.current_value) * 0.3
        self.voltage_sensor.current_value += (self.target_voltage - self.voltage_sensor.current_value) * 0.3
        
        v = self.voltage_sensor.read()
        i = self.current_sensor.read()
        t = self.temp_sensor.read()
        vib = self.vibration_sensor.read()

        if sensor_override is None:
            v = i = t = vib = None

        return v, i, t, vib, sensor_override

    def generate_payload(self):
        v, i, t, vib, override = self.update_physics()

        if override is None:
             health, status = 0, "Sensor Failure"
        else:
             health, status = self.health_engine.calculate_health(t, i, v, vib)

        self.frequency = random.uniform(49.9, 50.1)
        self.power_factor = random.uniform(0.9, 0.98) if self.fault_engine.get_fault() == "Normal" else random.uniform(0.7, 0.85)

        return {
            "transformerId": self.id,
            "timestamp": get_iso_timestamp(),
            "voltage": round(v, 2) if v is not None else None,
            "current": round(i, 2) if i is not None else None,
            "temperature": round(t, 2) if t is not None else None,
            "vibration": round(vib, 3) if vib is not None else None,
            "frequency": round(self.frequency, 2),
            "powerFactor": round(self.power_factor, 2),
            "load": round(self.load_percent, 1),
            "oilHealth": round(self.oil_health, 1),
            "humidity": round(self.humidity, 1),
            "healthScore": health,
            "status": status,
            "faultMode": self.fault_engine.get_fault()
        }
