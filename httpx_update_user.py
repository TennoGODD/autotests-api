import httpx

from tools.fakers import get_random_email

BASE_URL = "http://127.0.0.1:8000"
CREATE_ENDPOINT = "/api/v1/users"
LOGIN_ENDPOINT = "/api/v1/authentication/login"
UPDATE_ENDPOINT = "/api/v1/users/{user_id}"

PASSWORD = "string"
LAST_NAME = "string"
FIRST_NAME = "string"
MIDDLE_NAME = "string"


def create_user(client: httpx.Client) -> tuple[str, str]:
    email = get_random_email()
    response = client.post(
        CREATE_ENDPOINT,
        json={
            "email": email,
            "password": PASSWORD,
            "lastName": LAST_NAME,
            "firstName": FIRST_NAME,
            "middleName": MIDDLE_NAME,
        },
    )
    response.raise_for_status()
    data = response.json()
    user_id = data.get("id") or data["user"]["id"]
    return user_id, email


def login_user(client: httpx.Client, email: str) -> str:
    response = client.post(
        LOGIN_ENDPOINT,
        json={"email": email, "password": PASSWORD},
    )
    response.raise_for_status()
    return response.json()["token"]["accessToken"]


def update_user(client: httpx.Client, user_id: str, access_token: str) -> httpx.Response:
    response = client.patch(
        UPDATE_ENDPOINT.format(user_id=user_id),
        headers={"Authorization": f"Bearer {access_token}"},
        json={
            "email": get_random_email(),
            "lastName": LAST_NAME,
            "firstName": FIRST_NAME,
            "middleName": MIDDLE_NAME,
        },
    )
    response.raise_for_status()
    return response


def main() -> None:
    with httpx.Client(base_url=BASE_URL) as client:
        user_id, email = create_user(client)
        access_token = login_user(client, email)
        response = update_user(client, user_id, access_token)

        print(f"Status code: {response.status_code}")
        print(response.json())


if __name__ == "__main__":
    main()