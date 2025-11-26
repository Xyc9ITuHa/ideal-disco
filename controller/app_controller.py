# controller/app_controller.py
from typing import Dict, List, Any
from controller.iot_facade import IOTFacade
from devices.base_device import Device, LoggingDeviceDecorator
from devices.smart_speaker import SmartSpeakerDevice
from devices.smart_light import SmartLightDevice
from devices.smart_curtains import SmartCurtainsDevice  # <--- ADD THIS IMPORT

class AppController:
    def __init__(self):
        self.facade = IOTFacade()
        self._register_default_devices()
    
    def _register_default_devices(self):
        # 1. Speaker
        speaker = LoggingDeviceDecorator(
            SmartSpeakerDevice("speaker_001", "127.0.0.1", 8001)
        )
        # 2. Light
        light = LoggingDeviceDecorator(
            SmartLightDevice("light_001", "127.0.0.1", 8002)
        )
        # 3. Curtains (ADD THIS BLOCK)
        curtains = LoggingDeviceDecorator(
            SmartCurtainsDevice("curtains_001", "127.0.0.1", 8003)
        )
        
        self.facade.register_device(speaker)
        self.facade.register_device(light)
        self.facade.register_device(curtains) # <--- REGISTER IT

    # ... keep the rest of the methods (toggle_speaker, etc.) the same ...
    
    def get_all_status(self) -> List[Dict[str, Any]]:
        return self.facade.get_all_status()