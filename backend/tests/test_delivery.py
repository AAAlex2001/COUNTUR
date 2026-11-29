"""Тесты клиента СДЭК и разбора его ответов."""

import asyncio
import json
from urllib.parse import parse_qs

import pytest
from httpx import AsyncClient, ConnectError, MockTransport, Request, Response
from pydantic import SecretStr, ValidationError

from app.delivery.auth import CdekAuth
from app.delivery.client import CdekClient
from app.delivery.exceptions import CarrierUnavailableError, InvalidShipmentError
from app.delivery.responses import read_city_code, read_tariffs
from app.delivery.schemas import DeliveryEstimateIn
from app.delivery.usecases.estimate_delivery import EstimateDeliveryUseCase


def test_tariffs_refresh_rejected_token_and_reuse_replacement():
    tokens = []

    def respond(request: Request) -> Response:
        if request.url.path.endswith("/oauth/token"):
            assert parse_qs(request.content)[b"client_secret"] == [b"secret"]
            tokens.append(f"token-{len(tokens)}")
            return Response(200, json={"access_token": tokens[-1], "expires_in": 3600})

        if request.headers["Authorization"] == "Bearer token-0":
            return Response(401)

        if request.url.path.endswith("/location/cities"):
            assert request.url.params["city"] == "Омск"
            return Response(200, json=[{"city": "Омск", "code": 268}])

        payload = json.loads(request.content)
        assert payload["from_location"] == {"code": 44}
        assert payload["to_location"] == {"code": 268}
        assert payload["packages"] == [{"weight": 1500, "length": 30, "width": 20, "height": 10}]
        tariff = {"tariff_code": 1, "tariff_name": "Склад", "period_min": 2, "period_max": 4}
        expensive = {**tariff, "delivery_sum": 600}
        cheap = {**tariff, "delivery_sum": 300}
        return Response(200, json={"tariff_codes": [expensive, cheap]})

    async def calculate():
        auth = CdekAuth("account", SecretStr("secret"))
        shipment = DeliveryEstimateIn(city=" Омск ", weight=1500, length=30, width=20, height=10)
        async with AsyncClient(
            base_url="https://example.test/", transport=MockTransport(respond)
        ) as client:
            carrier = CdekClient(client, auth)
            usecase = EstimateDeliveryUseCase(carrier, origin_code=44, enabled=True)
            for _ in range(2):
                tariffs = await usecase.execute(shipment)
                assert [tariff.delivery_sum for tariff in tariffs] == [300, 600]

    asyncio.run(calculate())
    assert tokens == ["token-0", "token-1"]


@pytest.mark.parametrize(
    ("cities", "message"),
    [
        ([], "Город не найден"),
        ([{"city": "Омск", "code": 1}, {"city": "Омск", "code": 2}], "почтовый индекс"),
    ],
)
def test_destination_must_identify_one_city(cities, message):
    def respond(request: Request) -> Response:
        if request.url.path.endswith("/oauth/token"):
            return Response(200, json={"access_token": "token", "expires_in": 3600})
        assert request.url.path.endswith("/location/cities")
        return Response(200, json=cities)

    async def find():
        async with AsyncClient(
            base_url="https://example.test/", transport=MockTransport(respond)
        ) as client:
            carrier = CdekClient(client, CdekAuth("account", SecretStr("secret")))
            return await carrier.find_city_code("Омск", "")

    with pytest.raises(InvalidShipmentError) as error:
        asyncio.run(find())
    assert message in str(error.value)


def test_connection_failure_logs_endpoint_without_credentials(caplog):
    def offline(request: Request) -> Response:
        raise ConnectError("sensitive-error-details", request=request)

    async def find():
        async with AsyncClient(
            base_url="https://example.test/", transport=MockTransport(offline)
        ) as client:
            carrier = CdekClient(client, CdekAuth("account", SecretStr("secret")))
            return await carrier.find_city_code("Ангарск", "")

    with pytest.raises(CarrierUnavailableError):
        asyncio.run(find())
    assert "/oauth/token: ConnectError" in caplog.text
    assert "sensitive-error-details" not in caplog.text


@pytest.mark.parametrize(
    ("status", "error"),
    [(400, InvalidShipmentError), (422, InvalidShipmentError), (503, CarrierUnavailableError)],
)
def test_city_lookup_distinguishes_invalid_destination_from_carrier_failure(status, error):
    request = Request("GET", "https://example.test/v2/location/cities")
    with pytest.raises(error):
        read_city_code(Response(status, request=request), "Омск")


def test_postal_code_is_sent_with_city_and_picks_one_of_namesakes():
    def respond(request: Request) -> Response:
        if request.url.path.endswith("/oauth/token"):
            return Response(200, json={"access_token": "token", "expires_in": 3600})
        assert request.url.params["city"] == "Брянск"
        assert request.url.params["postal_code"] == "241000"
        return Response(200, json=[{"city": "Брянск", "code": 220}])

    async def find():
        async with AsyncClient(
            base_url="https://example.test/", transport=MockTransport(respond)
        ) as client:
            carrier = CdekClient(client, CdekAuth("account", SecretStr("secret")))
            return await carrier.find_city_code("Брянск", "241000")

    assert asyncio.run(find()) == 220


@pytest.mark.parametrize("postal_code", ["", "241000"])
def test_postal_code_is_empty_or_six_digits(postal_code):
    shipment = DeliveryEstimateIn(
        city="Брянск", postal_code=postal_code, weight=1, length=1, width=1, height=1
    )
    assert shipment.postal_code == postal_code


@pytest.mark.parametrize("postal_code", ["2410", "24100a", "2410000"])
def test_wrong_postal_code_is_rejected(postal_code):
    with pytest.raises(ValidationError):
        DeliveryEstimateIn(city="Брянск", postal_code=postal_code, weight=1, length=1, width=1, height=1)


@pytest.mark.parametrize(
    ("status", "data", "exception"),
    [
        (400, {}, InvalidShipmentError),
        (422, {}, InvalidShipmentError),
        (502, {}, CarrierUnavailableError),
        (200, {"errors": [{"code": "invalid_package"}]}, InvalidShipmentError),
        (200, {"tariff_codes": "missing list"}, CarrierUnavailableError),
        (200, {}, CarrierUnavailableError),
    ],
)
def test_tariff_response_distinguishes_invalid_shipment_from_carrier_failure(
    status, data, exception
):
    request = Request("POST", "https://example.test/v2/calculator/tarifflist")
    response = Response(status, json=data, request=request)

    with pytest.raises(exception):
        read_tariffs(response)


def test_rejected_credentials_make_carrier_unavailable(caplog):
    def respond(request: Request) -> Response:
        assert request.url.path.endswith("/oauth/token")
        return Response(401, json={"error": "invalid_client"})

    async def find():
        async with AsyncClient(
            base_url="https://example.test/", transport=MockTransport(respond)
        ) as client:
            carrier = CdekClient(client, CdekAuth("account", SecretStr("secret")))
            return await carrier.find_city_code("Омск", "")

    with pytest.raises(CarrierUnavailableError, match="не подтвердил авторизацию"):
        asyncio.run(find())
    assert "oauth/token: HTTP 401" in caplog.text
    assert "secret" not in caplog.text
