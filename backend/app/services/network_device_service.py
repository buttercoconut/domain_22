class NetworkDeviceService:
    """Service layer for network device operations.

    In a real implementation this would contain business logic such as
    SNMP polling, configuration management, or integration with external
    monitoring tools. For this skeleton we provide a simple placeholder
    method that returns mock status data.
    """

    def get_status(self, device):
        # Placeholder: return dummy status
        return {
            "device_id": device.id,
            "ip_address": device.ip_address,
            "status": "online",
            "uptime": "72 days",
            "interfaces": [
                {"name": "GigabitEthernet0/1", "status": "up"},
                {"name": "GigabitEthernet0/2", "status": "down"},
            ],
        }
