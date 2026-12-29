from typing import Any

from pydantic import BaseModel, Field, field_validator, model_validator
from typing import Optional


class TaskCreate(BaseModel):
    """Schema para criação de tarefa"""
    title: str = Field(..., min_length=1, max_length=200, description="Título da tarefa")
    done: bool = Field(default=False, description="Status da tarefa")

    @field_validator("title", mode="before")
    @classmethod
    def trim_title(cls, value: Any) -> Any:
        return value.strip() if isinstance(value, str) else value

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "title": "Revisar documentação",
                    "done": False
                }
            ]
        }
    }


class TaskUpdate(BaseModel):
    """Schema para atualização de tarefa"""
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    done: Optional[bool] = None

    @field_validator("title", mode="before")
    @classmethod
    def trim_title(cls, value: Any) -> Any:
        return value.strip() if isinstance(value, str) else value

    @model_validator(mode="after")
    def reject_null_updates(self):
        if "title" in self.model_fields_set and self.title is None:
            raise ValueError("title não pode ser nulo")
        if "done" in self.model_fields_set and self.done is None:
            raise ValueError("done não pode ser nulo")
        return self


class TaskResponse(BaseModel):
    """Schema para resposta de tarefa"""
    id: int
    title: str
    done: bool
    created_at: str

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": 1,
                    "title": "Revisar documentação",
                    "done": False,
                    "created_at": "2026-03-07T10:30:00"
                }
            ]
        }
    }
