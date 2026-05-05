from sqlalchemy import Column, Integer, String
from ..database import Base

class NetworkDevice(Base):
    __tablename__ = "network_devices"

    id = Column(Integer, primary_key=True, index=True)
    ip_address = Column(String, unique=True, nullable=False)
    hostname = Column(String)
    model = Column(String, nullable=False)
    vendor = Column(String, nullable=False)
    location = Column(String)

    def __repr__(self):
        return f"<NetworkDevice {self.ip_address} ({self.vendor} {self.model})>"
