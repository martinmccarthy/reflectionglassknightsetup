import time
import random

class SimulatedDevice:
    def __init__(self, name):
        self.name = name
        self.rssi = random.randint(-90, -40)

    def update_rssi(self):
        change = random.choice([-3,-2,-1,0,1,2,3])
        self.rssi = max(-90, min(-40, self.rssi + change))
        return self.rssi
    
    def detect_proximity(device):
        if device.rssi > -60:
            return f"{device.name} is very close! RSSI: {device.rssi}"
        elif device.rssi > -75:
            return f"{device.name} is nearby. RSSI: {device.rssi}"
        else:
            return f"{device.name} is far away. RSSI: {device.rssi}"
        
device = SimulatedDevice("SimPi")

