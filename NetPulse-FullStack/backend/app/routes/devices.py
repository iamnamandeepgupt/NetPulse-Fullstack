from fastapi import APIRouter, Depends, HTTPException, status

from app.models import AlertResponse, DeviceCreate, DeviceResponse, StatusUpdate
from app.repositories.device_repository import DeviceAlreadyExistsError, DeviceNotFoundError
from app.services.device_service import DeviceService

router = APIRouter()
_service = None


def get_service():
    return _service


def configure_service(service):
    global _service
    _service = service


@router.post("/devices", response_model=DeviceResponse, status_code=status.HTTP_201_CREATED, responses={409: {"description": "Device already exists"}})
def register_device(payload: DeviceCreate, service: DeviceService = Depends(get_service)):
    try:
        return service.register(payload.model_dump(mode="json"))
    except DeviceAlreadyExistsError as exc:
        raise HTTPException(status_code=409, detail="Device already exists") from exc


@router.get("/devices", response_model=list[DeviceResponse])
def list_devices(service: DeviceService = Depends(get_service)):
    return service.list()


@router.get("/devices/{device_id}", response_model=DeviceResponse, responses={404: {"description": "Device not found"}})
def get_device(device_id: str, service: DeviceService = Depends(get_service)):
    try:
        return service.get(device_id)
    except DeviceNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Device not found") from exc


@router.patch("/devices/{device_id}/status", response_model=DeviceResponse, responses={404: {"description": "Device not found"}})
def update_status(device_id: str, payload: StatusUpdate, service: DeviceService = Depends(get_service)):
    try:
        return service.update_status(device_id, payload.status)
    except DeviceNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Device not found") from exc


@router.get("/alerts", response_model=list[AlertResponse])
def list_alerts(service: DeviceService = Depends(get_service)):
    return service.repository.list_alerts()


@router.get("/health")
def health():
    return {"status": "ok"}
