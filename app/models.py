from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class TaskCreate(BaseModel):
    """Schema para criação de tarefa"""
    title: str = Field(..., min_length=1, max_length=200, description="Título da tarefa")
    done: bool = Field(default=False, description="Status da tarefa")

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "title": "Estudar DevOps",
                    "done": False
                }
            ]
        }
    }


class TaskUpdate(BaseModel):
    """Schema para atualização de tarefa"""
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    done: Optional[bool] = None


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
                    "title": "Estudar DevOps",
                    "done": False,
                    "created_at": "2026-03-07T10:30:00"
                }
            ]
        }
    }
