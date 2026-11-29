"""Маршруты расчёта доставки."""

from typing import Annotated

from fastapi import APIRouter, Depends

from app.delivery.dependencies import (
    get_delivery_availability_usecase,
    get_estimate_delivery_usecase,
)
from app.delivery.schemas import DeliveryAvailabilityOut, DeliveryEstimateIn, DeliveryTariffOut
from app.delivery.usecases.estimate_delivery import EstimateDeliveryUseCase
from app.delivery.usecases.get_delivery_availability import GetDeliveryAvailabilityUseCase

router = APIRouter(prefix="/delivery", tags=["delivery"])


@router.get("/availability")
async def delivery_availability(
    usecase: Annotated[GetDeliveryAvailabilityUseCase, Depends(get_delivery_availability_usecase)],
) -> DeliveryAvailabilityOut:
    """Проверить доступность доставки."""

    return usecase.execute()


@router.post("/estimate")
async def estimate_delivery(
    shipment: DeliveryEstimateIn,
    usecase: Annotated[EstimateDeliveryUseCase, Depends(get_estimate_delivery_usecase)],
) -> list[DeliveryTariffOut]:
    """Рассчитать доставку заказа."""

    return await usecase.execute(shipment)
