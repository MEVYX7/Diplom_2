import requests


class StellarBurgersApiClient:
    def __init__(self, base_url):
        self.base_url = base_url.rstrip("/")

    def _url(self, path):
        return f"{self.base_url}{path}"

    def register_user(self, payload):
        return requests.post(self._url("/api/auth/register"), json=payload)

    def login_user(self, payload):
        return requests.post(self._url("/api/auth/login"), json=payload)

    def delete_user(self, access_token):
        headers = {"Authorization": access_token}
        return requests.delete(self._url("/api/auth/user"), headers=headers)

    def get_ingredients(self):
        return requests.get(self._url("/api/ingredients"))

    def create_order(self, ingredients, access_token=None):
        headers = {}
        if access_token:
            headers["Authorization"] = access_token
        return requests.post(
            self._url("/api/orders"),
            json={"ingredients": ingredients},
            headers=headers,
        )
