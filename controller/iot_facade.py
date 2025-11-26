import requests
from typing import Dict, Any, List

class IOTFacade:
    def __init__(self):
        self.devices = {}

    def register_device(self, device) -> str:
        """Stores the device config (IP/Port) for later use."""
        self.devices[device.device_id] = device
        return device.device_id

    def get_device_status(self, device_id: str) -> Dict[str, Any]:
        device = self.devices.get(device_id)
        if not device:
            return {}
        try:
            # Make HTTP request to the microservice
            url = f"http://{device.host}:{device.port}/status"
            response = requests.get(url, timeout=2)
            if response.status_code == 200:
                return response.json()
        except Exception as e:
            print(f"Error connecting to {device_id}: {e}")
            # Return an offline status so the dashboard doesn't crash
            return {
                "device_id": device_id, 
                "type": "offline", 
                "connection": f"{device.host}:{device.port}",
                "error": "Unreachable"
            }
        return {}

    def perform_device_action(self, device_id: str, action: str, **kwargs) -> bool:
        device = self.devices.get(device_id)
        if not device:
            return False
        
        try:
            url = ""
            # Map logical actions to specific Microservice endpoints
            if action == "power":
                state = kwargs.get("state") # "on", "off", "open", "close"
                url = f"http://{device.host}:{device.port}/power/{state}"
                response = requests.post(url)
                return response.status_code == 200
            
            elif action == "set_volume":
                level = kwargs.get("level")
                url = f"http://{device.host}:{device.port}/volume/{level}"
                response = requests.post(url)
                return response.status_code == 200

            elif action == "set_brightness":
                level = kwargs.get("level")
                url = f"http://{device.host}:{device.port}/brightness/{level}"
                response = requests.post(url)
                return response.status_code == 200

            elif action == "position":
                value = kwargs.get("value")
                url = f"http://{device.host}:{device.port}/position/{value}"
                response = requests.post(url)
                return response.status_code == 200
                
        except Exception as e:
            print(f"Error performing action on {device_id}: {e}")
        return False

    def get_all_status(self) -> List[Dict[str, Any]]:
        results = []
        for device_id in self.devices:
            results.append(self.get_device_status(device_id))
        return results