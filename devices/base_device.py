from typing import Dict, Any

class Device:
    def __init__(self, device_id: str, host: str, port: int):
        self.device_id = device_id
        self.host = host
        self.port = port

    def get_status(self) -> Dict[str, Any]:
        raise NotImplementedError

    def perform_action(self, action: str, **kwargs) -> bool:
        raise NotImplementedError

class LoggingDeviceDecorator(Device):
    """
    Wrapper to log actions. 
    Note: In this microservice architecture, this wraps the configuration object.
    Real logging of HTTP requests would typically happen in the Facade or the Service itself.
    """
    def __init__(self, device: Device):
        self.device = device
        super().__init__(device.device_id, device.host, device.port)
    
    def get_status(self) -> Dict[str, Any]:
        print(f"[LOG] Getting status for {self.device_id}")
        return self.device.get_status()
        
    def perform_action(self, action: str, **kwargs) -> bool:
        print(f"[LOG] Action {action} on {self.device_id} with {kwargs}")
        return self.device.perform_action(action, **kwargs)
    
    # Forward other attribute access (like 'run_server' or 'app') to the real device
    def __getattr__(self, name):
        return getattr(self.device, name)