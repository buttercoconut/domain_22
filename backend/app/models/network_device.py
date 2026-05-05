from pydantic import BaseModel, Field
from typing import Optional

class NetworkDeviceBase(BaseModel):
    ip_address: str = Field(..., example="192.168.1.10")
    hostname: Optional[str] = Field(None, example="switch-01")
    model: str = Field(..., example="Cisco Catalyst 9300")
    vendor: str = Field(..., example="Cisco")
    location: Optional[str] = Field(None, example="Data Center 1")

class NetworkDeviceCreate(NetworkDeviceBase):
    pass

class NetworkDeviceRead(NetworkDeviceBase):
    id: int

    class Config:
        orm_mode = True
