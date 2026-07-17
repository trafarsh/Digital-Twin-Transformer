import random

class Sensor:
    def __init__(self, name: str, min_val: float, max_val: float):
        self.name = name
        self.min_val = min_val
        self.max_val = max_val
        self.current_value = random.uniform(min_val, max_val)

    def read(self) -> float:
        return self.current_value

class ACS712CurrentSensor(Sensor):
    def read(self) -> float:
        noise = random.uniform(-0.01, 0.01) * self.current_value
        return self.current_value + noise

class ZMPT101BVoltageSensor(Sensor):
    def read(self) -> float:
        noise = random.uniform(-0.5, 0.5)
        return self.current_value + noise

class DS18B20TemperatureSensor(Sensor):
    def read(self) -> float:
        noise = random.uniform(-0.1, 0.1)
        return self.current_value + noise

class MPU6050VibrationSensor(Sensor):
    def read(self) -> float:
        noise = random.uniform(-0.02, 0.02)
        return max(0.0, self.current_value + noise)
