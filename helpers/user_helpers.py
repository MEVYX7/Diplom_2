from faker import Faker


fake = Faker()


def generate_email():
    return fake.unique.email()


def generate_password():
    return fake.password(length=10, special_chars=False)


def generate_name():
    return fake.first_name()


def generate_unique_user_payload():
    return {
        "email": generate_email(),
        "password": generate_password(),
        "name": generate_name(),
    }


def payload_without_required_field(field_name):
    payload = generate_unique_user_payload()
    payload.pop(field_name, None)
    return payload


def assert_success(response, expected_status=200):
    body = response.json()
    assert response.status_code == expected_status
    assert body.get("success") is True


def assert_error(response, expected_status):
    body = response.json()
    assert response.status_code == expected_status
    assert body.get("success") is False
