from typing import TypedDict

from httpx import Response

from clients.api_client import APIClient
from clients.private_http_builder import (
    AuthenticationUserDict,
    get_private_http_client
)


class Exercise(TypedDict):
    id: str
    title: str
    courseId: str
    maxScore: int
    minScore: int
    orderIndex: int
    description: str
    estimatedTime: str


class GetExercisesQueryDict(TypedDict):
    courseId: str


class CreateExerciseRequestDict(TypedDict):
    title: str
    courseId: str
    maxScore: int
    minScore: int
    orderIndex: int
    description: str
    estimatedTime: str


class UpdateExerciseRequestDict(TypedDict, total=False):
    title: str
    maxScore: int
    minScore: int
    orderIndex: int
    description: str
    estimatedTime: str


class GetExerciseResponseDict(TypedDict):
    exercise: Exercise


class GetExercisesResponseDict(TypedDict):
    exercises: list[Exercise]


class CreateExerciseResponseDict(TypedDict):
    exercise: Exercise


class UpdateExerciseResponseDict(TypedDict):
    exercise: Exercise

class ExercisesClient(APIClient):
    """Клиент для работы с API заданий."""

    def get_exercise_api(self, exercise_id: str) -> Response:
        """Получает задание по идентификатору."""
        return self.get(f"/api/v1/exercises/{exercise_id}")

    def get_exercises_api(self, query: GetExercisesQueryDict) -> Response:
        """Получает список заданий курса."""
        return self.get("/api/v1/exercises", params=query)

    def create_exercise_api(
        self, request: CreateExerciseRequestDict
    ) -> Response:
        """Создаёт новое задание."""
        return self.post("/api/v1/exercises", json=request)

    def update_exercise_api(
        self, exercise_id: str, request: UpdateExerciseRequestDict
    ) -> Response:
        """Обновляет существующее задание."""
        return self.patch(
            f"/api/v1/exercises/{exercise_id}",
            json=request
        )

    def delete_exercise_api(self, exercise_id: str) -> Response:
        """Удаляет задание по идентификатору."""
        return self.delete(f"/api/v1/exercises/{exercise_id}")

    def get_exercise(
        self, exercise_id: str
    ) -> GetExerciseResponseDict:
        """Возвращает данные задания."""
        response = self.get_exercise_api(exercise_id)
        return response.json()

    def get_exercises(
        self, query: GetExercisesQueryDict
    ) -> GetExercisesResponseDict:
        """Возвращает список заданий курса."""
        response = self.get_exercises_api(query)
        return response.json()

    def create_exercise(
        self, request: CreateExerciseRequestDict
    ) -> CreateExerciseResponseDict:
        """Создаёт задание и возвращает его данные."""
        response = self.create_exercise_api(request)
        return response.json()

    def update_exercise(
        self, exercise_id: str, request: UpdateExerciseRequestDict
    ) -> UpdateExerciseResponseDict:
        """Обновляет задание и возвращает его данные."""
        response = self.update_exercise_api(exercise_id, request)
        return response.json()

def get_exercises_client(
    user: AuthenticationUserDict
) -> ExercisesClient:
    """Создаёт авторизованный клиент для работы с заданиями."""
    return ExercisesClient(
        client=get_private_http_client(user)
    )