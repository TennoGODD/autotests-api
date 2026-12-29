from pydantic import BaseModel, Field, ConfigDict


class ExerciseSchema(BaseModel):
    """Описание структуры задания."""

    model_config = ConfigDict(populate_by_name=True)

    id: str
    title: str
    course_id: str = Field(alias="courseId")
    max_score: int = Field(alias="maxScore")
    min_score: int = Field(alias="minScore")
    order_index: int = Field(alias="orderIndex")
    description: str
    estimated_time: str = Field(alias="estimatedTime")


class CreateExerciseRequestSchema(BaseModel):
    """Описание запроса на создание задания."""

    model_config = ConfigDict(populate_by_name=True)

    title: str
    course_id: str = Field(alias="courseId")
    max_score: int = Field(alias="maxScore")
    min_score: int = Field(alias="minScore")
    order_index: int = Field(alias="orderIndex")
    description: str
    estimated_time: str = Field(alias="estimatedTime")


class CreateExerciseResponseSchema(BaseModel):
    """Описание ответа создания задания."""

    exercise: ExerciseSchema


class UpdateExerciseRequestSchema(BaseModel):
    """Описание запроса на обновление задания."""

    model_config = ConfigDict(populate_by_name=True)

    title: str | None = None
    max_score: int | None = Field(default=None, alias="maxScore")
    min_score: int | None = Field(default=None, alias="minScore")
    order_index: int | None = Field(default=None, alias="orderIndex")
    description: str | None = None
    estimated_time: str | None = Field(
        default=None, alias="estimatedTime"
    )


class UpdateExerciseResponseSchema(BaseModel):
    """Описание ответа обновления задания."""

    exercise: ExerciseSchema


class GetExerciseResponseSchema(BaseModel):
    """Описание ответа получения задания."""

    exercise: ExerciseSchema


class GetExercisesQuerySchema(BaseModel):
    """Описание параметров запроса списка заданий."""

    model_config = ConfigDict(populate_by_name=True)

    course_id: str = Field(alias="courseId")


class GetExercisesResponseSchema(BaseModel):
    """Описание ответа получения списка заданий."""

    exercises: list[ExerciseSchema]