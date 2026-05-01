import pytest

from helpers.api_requests import StellarBurgersApiClient
from helpers.user_helpers import generate_unique_user_payload


BASE_URL = "https://stellarburgers.education-services.ru"


@pytest.fixture
def api_client():
    return StellarBurgersApiClient(BASE_URL)


@pytest.fixture
def unique_user_payload():
    return generate_unique_user_payload()


@pytest.fixture
def created_user(api_client):
    last_response = None
    payload = None
    access_token = None

    for _ in range(3):
        payload = generate_unique_user_payload()
        response = api_client.register_user(payload)
        last_response = response
        body = response.json()
        access_token = body.get("accessToken")
        if response.status_code == 200 and body.get("success") is True and access_token:
            break
    else:
        raise AssertionError(
            f"Could not create test user. "
            f"status={last_response.status_code}, body={last_response.text}"
        )

    yield {"payload": payload, "response": response, "access_token": access_token}

    if access_token:
        api_client.delete_user(access_token)


@pytest.fixture
def auth_access_token(created_user):
    return created_user["access_token"]


@pytest.fixture
def valid_ingredient_ids(api_client):
    response = api_client.get_ingredients()
    body = response.json()
    assert response.status_code == 200, "Ingredients endpoint is unavailable"
    assert body.get("success") is True, "Ingredients response has unexpected format"
    ingredients = body.get("data", [])
    assert len(ingredients) >= 2, "Not enough ingredients to build a test order"
    return [ingredients[0]["_id"], ingredients[1]["_id"]]
