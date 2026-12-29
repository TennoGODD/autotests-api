from clients.private_http_builder import AuthenticationUserSchema
from clients.users.private_users_client import get_private_users_client
from clients.users.public_users_client import get_public_users_client
from clients.users.users_schema import (
    CreateUserRequestSchema,
    GetUserResponseSchema
)
from tools.assertions.schema import validate_json_schema
from tools.fakers import get_random_email


# Инициализируем публичный клиент
public_users_client = get_public_users_client()

# Создаём пользователя
create_user_request = CreateUserRequestSchema(
    email=get_random_email(),
    password="string",
    last_name="string",
    first_name="string",
    middle_name="string"
)

create_user_response = public_users_client.create_user(
    create_user_request
)

# Подготавливаем данные для авторизации
authentication_user = AuthenticationUserSchema(
    email=create_user_request.email,
    password=create_user_request.password
)

# Инициализируем приватный клиент
private_users_client = get_private_users_client(
    authentication_user
)

# Получаем данные созданного пользователя
get_user_response = private_users_client.get_user_api(
    create_user_response.user.id
)

# Генерируем JSON-схему из Pydantic-модели
get_user_response_schema = GetUserResponseSchema.model_json_schema()

# Валидируем JSON-ответ от API
validate_json_schema(
    instance=get_user_response.json(),
    schema=get_user_response_schema
)

print("JSON schema validation passed successfully")