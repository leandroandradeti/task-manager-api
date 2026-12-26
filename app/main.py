from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from typing import List
from contextlib import asynccontextmanager
from app.database import init_db, get_db_connection
from app.models import TaskCreate, TaskUpdate, TaskResponse
import os
import secrets


TASK_API_TOKEN = os.getenv("TASK_API_TOKEN")
bearer_scheme = HTTPBearer(auto_error=False)


def require_api_token(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
):
    """Requer um token Bearer configurado para acessar as tarefas."""
    if not TASK_API_TOKEN:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Autenticação não configurada. Defina TASK_API_TOKEN.",
        )

    if credentials is None or not secrets.compare_digest(
        credentials.credentials.encode("utf-8"),
        TASK_API_TOKEN.encode("utf-8"),
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token ausente ou inválido",
            headers={"WWW-Authenticate": "Bearer"},
        )


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Gerencia o ciclo de vida da aplicação"""
    # Startup: Inicializa o banco de dados
    init_db()
    yield
    # Shutdown: Limpeza (se necessário)


app = FastAPI(
    title="Task Manager API",
    description="API simples para gerenciamento de tarefas - Demonstração DevOps",
    version="1.0.0",
    docs_url="/api",
    redoc_url="/api/docs",
    lifespan=lifespan
)

# Configuração CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Servir arquivos estáticos (frontend)
static_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "static")
if os.path.exists(static_dir):
    app.mount("/static", StaticFiles(directory=static_dir), name="static")


@app.get("/", include_in_schema=False)
def read_root():
    """Serve a interface web do Task Manager"""
    static_file = os.path.join(static_dir, "index.html")
    if os.path.exists(static_file):
        return FileResponse(static_file)
    return {"message": "Task Manager API", "docs": "/api"}


@app.get("/health", tags=["Health"])
def health_check():
    """Endpoint de health check"""
    return {"status": "healthy", "service": "task-manager-api"}


@app.get(
    "/tasks",
    response_model=List[TaskResponse],
    tags=["Tasks"],
    dependencies=[Depends(require_api_token)],
)
def list_tasks():
    """Lista todas as tarefas"""
    with get_db_connection() as conn:
        cursor = conn.execute("SELECT * FROM tasks ORDER BY created_at DESC")
        tasks = cursor.fetchall()
        return [dict(task) for task in tasks]


@app.get(
    "/tasks/{task_id}",
    response_model=TaskResponse,
    tags=["Tasks"],
    dependencies=[Depends(require_api_token)],
)
def get_task(task_id: int):
    """Busca uma tarefa específica pelo ID"""
    with get_db_connection() as conn:
        cursor = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
        task = cursor.fetchone()
        
        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Tarefa com ID {task_id} não encontrada"
            )
        
        return dict(task)


@app.post(
    "/tasks",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Tasks"],
    dependencies=[Depends(require_api_token)],
)
def create_task(task: TaskCreate):
    """Cria uma nova tarefa"""
    with get_db_connection() as conn:
        cursor = conn.execute(
            "INSERT INTO tasks (title, done) VALUES (?, ?)",
            (task.title, task.done)
        )
        task_id = cursor.lastrowid
        
        cursor = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
        new_task = cursor.fetchone()
        
        return dict(new_task)


@app.put(
    "/tasks/{task_id}",
    response_model=TaskResponse,
    tags=["Tasks"],
    dependencies=[Depends(require_api_token)],
)
def update_task(task_id: int, task_update: TaskUpdate):
    """Atualiza uma tarefa existente"""
    with get_db_connection() as conn:
        # Verifica se a tarefa existe
        cursor = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
        existing_task = cursor.fetchone()
        
        if not existing_task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Tarefa com ID {task_id} não encontrada"
            )
        
        # Atualiza apenas os campos fornecidos
        update_data = task_update.model_dump(exclude_unset=True)
        
        if update_data:
            fields = []
            values = []
            for key, value in update_data.items():
                fields.append(f"{key} = ?")
                values.append(value)
            
            values.append(task_id)
            query = f"UPDATE tasks SET {', '.join(fields)} WHERE id = ?"
            conn.execute(query, values)
        
        # Retorna a tarefa atualizada
        cursor = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
        updated_task = cursor.fetchone()
        
        return dict(updated_task)


@app.delete(
    "/tasks/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    tags=["Tasks"],
    dependencies=[Depends(require_api_token)],
)
def delete_task(task_id: int):
    """Deleta uma tarefa"""
    with get_db_connection() as conn:
        cursor = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
        task = cursor.fetchone()
        
        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Tarefa com ID {task_id} não encontrada"
            )
        
        conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        
        return None
