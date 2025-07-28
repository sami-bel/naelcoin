from fastapi import APIRouter, Depends
from services.signal_service import SignalService
from schemas.signal import SignalResponse

router = APIRouter()

@router.get("/{symbol}", response_model=SignalResponse)
def get_signal(symbol: str, service: SignalService = Depends()):
    return service.analyze(symbol)
