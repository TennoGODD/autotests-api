from httpx import Response

from clients.api_client import APIClient
from clients.private_http_builder import (
    get_private_http_client,
    AuthenticationUserSchema
)
from clients.users.users_schema import (
    UpdateUserRequestSchema,
    GetUserResponseSchema
)


class PrivateUsersClient(APIClient):
    """Клиент для работы с /api/v1/users."""

    def get_user_me_api(self) -> Response:
        """Получает текущего пользователя."""

        return self.get("/api/v1/users/me")

    def get_user_api(self, user_id: str) -> Response:
        """Получает пользователя по идентификатору."""

        return self.get(f"/api/v1/users/{user_id}")

    def update_user_api(
        self, user_id: str, request: UpdateUserRequestSchema
    ) -> Response:
        """Обновляет пользователя по идентификатору."""

        return self.patch(
            f"/api/v1/users/{user_id}",
            json=request.model_dump(by_alias=True)
        )

    def delete_user_api(self, user_id: str) -> Response:
        """Удаляет пользователя по идентификатору."""

        return self.delete(f"/api/v1/users/{user_id}")

    def get_user(self, user_id: str) -> GetUserResponseSchema:
        """Получает пользователя и валидирует ответ."""

        response = self.get_user_api(user_id)
        return GetUserResponseSchema.model_validate_json(response.text)


def get_private_users_client(
    user: AuthenticationUserSchema
) -> PrivateUsersClient:
    """Создаёт приватный клиент пользователей."""

    return PrivateUsersClient(client=get_private_http_client(user))