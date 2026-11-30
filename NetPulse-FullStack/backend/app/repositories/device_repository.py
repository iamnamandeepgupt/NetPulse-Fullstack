class DeviceAlreadyExistsError(Exception):
    pass


class DeviceNotFoundError(Exception):
    pass


class InMemoryDeviceRepository:
    def __init__(self):
        self.devices = {}
        self.alerts = []

    def add_device(self, device):
        if device["device_id"] in self.devices:
            raise DeviceAlreadyExistsError(device["device_id"])
        self.devices[device["device_id"]] = dict(device)
        return dict(self.devices[device["device_id"]])

    def list_devices(self):
        return [dict(device) for device in self.devices.values()]

    def get_device(self, device_id):
        device = self.devices.get(device_id)
        return dict(device) if device else None

    def update_status(self, device_id, status):
        device = self.devices.get(device_id)
        if not device:
            return None
        device["status"] = status
        return dict(device)

    def save_alert(self, alert):
        saved = dict(alert)
        self.alerts.append(saved)
        return dict(saved)

    def list_alerts(self):
        return [dict(alert) for alert in self.alerts]
