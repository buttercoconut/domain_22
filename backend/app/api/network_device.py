from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..models.network_device import NetworkDevice as DBNetworkDevice, NetworkDeviceCreate, NetworkDeviceRead
from ..services.network_device_service import NetworkDeviceService
from ..database import get_db

router = APIRouter()

service = NetworkDeviceService()

@router.get("/devices", response_model=list[NetworkDeviceRead])
async def list_devices(db: Session = Depends(get_db)):
    devices = db.query(DBNetworkDevice).all()
    return [NetworkDeviceRead.from_orm(d) for d in devices]

@router.post("/devices", response_model=NetworkDeviceRead, status_code=status.HTTP_201_CREATED)
async def create_device(device: NetworkDeviceCreate, db: Session = Depends(get_db)):
    existing = db.query(DBNetworkDevice).filter_by(ip_address=device.ip_address).first()
    if existing:
        raise HTTPException(status_code=400, detail="Device with this IP already exists")
    db_device = DBNetworkDevice(**device.dict())
    db.add(db_device)
    db.commit()
    db.refresh(db_device)
    return NetworkDeviceRead.from_orm(db_device)

@router.get("/devices/{device_id}/status", response_model=dict)
async def get_status(device_id: int, db: Session = Depends(get_db)):
    device = db.query(DBNetworkDevice).filter_by(id=device_id).first()
    if not device:
        raise HTTPException(status_code=404, detail="Device not found")
    status_info = service.get_status(device)
    return status_info
