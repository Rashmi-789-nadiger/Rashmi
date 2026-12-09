
import requests


class KisiConnector:

    BASE_URL = "https://api.kisi.io"

    def __init__(self, api_key=None):
        self.api_key = api_key

    def get_headers(self):
        return {
            "Authorization": f"KISI-LOGIN {self.api_key}",
            "Accept": "application/json",
            "Content-Type": "application/json"
        }

    def get_users(self):
        url = f"{self.BASE_URL}/users"

        response = requests.get(
            url,
            headers=self.get_headers(),
            timeout=30
        )

        response.raise_for_status()

        return response.json()


if __name__ == "__main__":
    connector = KisiConnector()
    print("Kisi connector initialized successfully.")
