import httpx
import json

BASE_URL = "http://127.0.0.1:8000"
LOGIN_ENDPOINT = "/api/v1/authentication/login"
USER_ME_ENDPOINT = "/api/v1/users/me"

EMAIL = "user@example.com"
PASSWORD = "string"


def login(client: httpx.Client):
    response = client.post(
        LOGIN_ENDPOINT,
        json={"email": EMAIL, "password": PASSWORD},
    )
    response.raise_for_status()
    return response.json()["token"]["accessToken"]


def get_user_me(client: httpx.Client, access_token: str):
    return client.get(
        USER_ME_ENDPOINT,
        headers={"Authorization": f"Bearer {access_token}"},
    )


def main():
    with httpx.Client(base_url=BASE_URL) as client:
        access_token = login(client)
        response = get_user_me(client, access_token)

        print(f"Status code: {response.status_code}")
        print(json.dumps(response.json(), indent=4))


if __name__ == "__main__":
    main()