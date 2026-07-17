import requests
import logging

logger = logging.getLogger("APIClient")

class APIClient:
    def __init__(self, url: str):
        self.url = url

    def send_data(self, payload: dict):
        try:
            response = requests.post(self.url, json=payload, timeout=0.5)
            if response.status_code not in (200, 201) and response.status_code != 404:
                logger.debug(f"Backend returned {response.status_code}")
        except requests.exceptions.RequestException as e:
            pass # Keep it quiet so it doesn't spam logs if backend is off
