from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from app.database import init_db, get_db_connection
from app.models import TaskCreate, TaskUpdate, TaskResponse

app = FastAPI(
    title="Task Manager API",
    description="API simples para gerenciamento de tarefas - Demonstração DevOps",
    version="1.0.0",
    docs_url="/",
    redoc_url="/docs"
)

# Configuração CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup_event():
    """Inicializa o banco de dados ao iniciar a aplicação"""
    init_db()


@app.get("/health", tags=["Health"])
def health_check():
    """Endpoint de health check"""
    return {"status": "healthy", "service": "task-manager-api"}


@app.get("/tasks", response_model=List[TaskResponse], tags=["Tasks"])
def list_tasks():
    """Lista todas as tarefas"""
    with get_db_connection() as conn:
        cursor = conn.execute("SELECT * FROM tasks ORDER BY created_at DESC")
        tasks = cursor.fetchall()
        return [dict(task) for task in tasks]


@app.get("/tasks/{task_id}", response_model=TaskResponse, tags=["Tasks"])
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


@app.post("/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED, tags=["Tasks"])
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


@app.put("/tasks/{task_id}", response_model=TaskResponse, tags=["Tasks"])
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


@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Tasks"])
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
