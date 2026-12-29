from pydantic import BaseModel, Field, ConfigDict

from clients.files.files_schema import FileSchema
from clients.users.users_schema import UserSchema


class CourseSchema(BaseModel):
    """Описание структуры курса."""

    model_config = ConfigDict(populate_by_name=True)

    id: str
    title: str
    max_score: int = Field(alias="maxScore")
    min_score: int = Field(alias="minScore")
    description: str
    estimated_time: str = Field(alias="estimatedTime")
    preview_file: FileSchema = Field(alias="previewFile")
    created_by_user: UserSchema = Field(alias="createdByUser")


class CreateCourseRequestSchema(BaseModel):
    """Описание запроса на создание курса."""

    model_config = ConfigDict(populate_by_name=True)

    title: str
    max_score: int = Field(alias="maxScore")
    min_score: int = Field(alias="minScore")
    description: str
    estimated_time: str = Field(alias="estimatedTime")
    preview_file_id: str = Field(alias="previewFileId")
    created_by_user_id: str = Field(alias="createdByUserId")


class CreateCourseResponseSchema(BaseModel):
    """Описание ответа создания курса."""

    course: CourseSchema


class UpdateCourseRequestSchema(BaseModel):
    """Описание запроса на обновление курса."""

    model_config = ConfigDict(populate_by_name=True)

    title: str | None = None
    max_score: int | None = Field(default=None, alias="maxScore")
    min_score: int | None = Field(default=None, alias="minScore")
    description: str | None = None
    estimated_time: str | None = Field(
        default=None, alias="estimatedTime"
    )
    preview_file_id: str | None = Field(
        default=None, alias="previewFileId"
    )


class UpdateCourseResponseSchema(BaseModel):
    """Описание ответа обновления курса."""

    course: CourseSchema


class GetCourseResponseSchema(BaseModel):
    """Описание ответа получения курса."""

    course: CourseSchema


class GetCoursesQuerySchema(BaseModel):
    """Описание параметров запроса списка курсов."""

    model_config = ConfigDict(populate_by_name=True)

    user_id: str = Field(alias="userId")


class GetCoursesResponseSchema(BaseModel):
    """Описание ответа получения списка курсов."""

    courses: list[CourseSchema]