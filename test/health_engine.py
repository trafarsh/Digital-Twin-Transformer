from typing import Tuple

class HealthEngine:
    def __init__(self, weights: dict):
        self.weights = weights

    def calculate_health(self, temp: float, current: float, voltage: float, vibration: float) -> Tuple[int, str]:
        if temp < 35: temp_score = 100
        elif temp < 65: temp_score = 100 - ((temp - 35) / 30) * 20
        elif temp < 85: temp_score = 80 - ((temp - 65) / 20) * 40
        else: temp_score = max(0, 40 - ((temp - 85) / 15) * 40)

        if current < 80: current_score = 100
        elif current < 120: current_score = 100 - ((current - 80) / 40) * 60
        else: current_score = max(0, 40 - ((current - 120) / 40) * 40)

        if 225 <= voltage <= 235:
            volt_score = 100
        else:
            diff = min(abs(voltage - 230), 30)
            volt_score = 100 - (diff / 30) * 100

        if vibration < 0.4: vib_score = 100
        elif vibration < 0.8: vib_score = 100 - ((vibration - 0.4) / 0.4) * 40
        else: vib_score = max(0, 60 - ((vibration - 0.8) / 1.7) * 60)

        final_score = (
            temp_score * self.weights.get("temperature", 0.4) +
            current_score * self.weights.get("current", 0.25) +
            volt_score * self.weights.get("voltage", 0.15) +
            vib_score * self.weights.get("vibration", 0.2)
        )
        
        final_score = int(final_score)
        
        if final_score >= 90: status = "Excellent"
        elif final_score >= 75: status = "Good"
        elif final_score >= 50: status = "Warning"
        elif final_score >= 25: status = "Critical"
        else: status = "Failed"
        
        return final_score, status
