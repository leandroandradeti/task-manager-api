import pytest
import os

# Configurar o token antes de importar a aplicação.
os.environ["TASK_API_TOKEN"] = "test-token"

from fastapi.testclient import TestClient
from app.main import app
from app.database import init_db


@pytest.fixture(autouse=True)
def reset_database(tmp_path, monkeypatch):
    """Usa um banco isolado por teste."""
    monkeypatch.setattr("app.database.DATABASE_NAME", str(tmp_path / "tasks.db"))
    init_db()


@pytest.fixture
def client():
    """Fixture para criar um cliente de teste"""
    with TestClient(app, headers={"Authorization": "Bearer test-token"}) as test_client:
        yield test_client


def test_health_check(client):
    """Testa o endpoint de health check"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_root_serves_the_task_manager_interface(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "Task Manager" in response.text


@pytest.mark.parametrize(
    ("method", "path"),
    [
        ("get", "/tasks"),
        ("get", "/tasks/1"),
        ("post", "/tasks"),
        ("put", "/tasks/1"),
        ("delete", "/tasks/1"),
    ],
)
@pytest.mark.parametrize("authorization", ["", "Bearer invalid"])
def test_task_routes_require_a_valid_token(client, method, path, authorization):
    response = getattr(client, method)(
        path,
        headers={"Authorization": authorization},
    )
    assert response.status_code == 401


def test_task_routes_fail_closed_without_a_configured_token(client, monkeypatch):
    monkeypatch.setattr("app.main.TASK_API_TOKEN", None)
    assert client.get("/tasks").status_code == 503


def test_create_task(client):
    """Testa criação de uma tarefa"""
    task_data = {
        "title": "Revisar documentação",
        "done": False
    }
    
    response = client.post("/tasks", json=task_data)
    assert response.status_code == 201
    
    data = response.json()
    assert data["title"] == task_data["title"]
    assert data["done"] == task_data["done"]
    assert "id" in data
    assert "created_at" in data


def test_create_task_default_done(client):
    """Testa criação de tarefa com valor padrão de done"""
    task_data = {
        "title": "Nova tarefa"
    }
    
    response = client.post("/tasks", json=task_data)
    assert response.status_code == 201
    assert response.json()["done"] is False


def test_create_task_invalid_title(client):
    """Testa criação de tarefa com título inválido"""
    task_data = {
        "title": "",
        "done": False
    }
    
    response = client.post("/tasks", json=task_data)
    assert response.status_code == 422  # Validation error


def test_create_task_trims_title_and_rejects_whitespace_only(client):
    response = client.post("/tasks", json={"title": "  Revisar documentação  "})
    assert response.status_code == 201
    assert response.json()["title"] == "Revisar documentação"

    invalid_response = client.post("/tasks", json={"title": "   "})
    assert invalid_response.status_code == 422


def test_list_tasks_empty(client):
    """Testa listagem de tarefas quando não há nenhuma"""
    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.json() == []


def test_list_tasks(client):
    """Testa listagem de tarefas"""
    # Cria algumas tarefas
    tasks = [
        {"title": "Tarefa 1", "done": False},
        {"title": "Tarefa 2", "done": True},
        {"title": "Tarefa 3", "done": False}
    ]
    
    for task in tasks:
        client.post("/tasks", json=task)
    
    response = client.get("/tasks")
    assert response.status_code == 200
    
    data = response.json()
    assert len(data) == 3
    assert all("id" in task for task in data)


def test_get_task(client):
    """Testa busca de uma tarefa específica"""
    # Cria uma tarefa
    task_data = {"title": "Tarefa teste", "done": False}
    create_response = client.post("/tasks", json=task_data)
    task_id = create_response.json()["id"]
    
    # Busca a tarefa
    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 200
    
    data = response.json()
    assert data["id"] == task_id
    assert data["title"] == task_data["title"]


def test_get_task_not_found(client):
    """Testa busca de tarefa inexistente"""
    response = client.get("/tasks/999")
    assert response.status_code == 404
    assert "não encontrada" in response.json()["detail"]


def test_update_task(client):
    """Testa atualização de uma tarefa"""
    # Cria uma tarefa
    task_data = {"title": "Tarefa original", "done": False}
    create_response = client.post("/tasks", json=task_data)
    task_id = create_response.json()["id"]
    
    # Atualiza a tarefa
    update_data = {"title": "Tarefa atualizada", "done": True}
    response = client.put(f"/tasks/{task_id}", json=update_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["title"] == update_data["title"]
    assert data["done"] == update_data["done"]


def test_update_task_partial(client):
    """Testa atualização parcial de uma tarefa"""
    # Cria uma tarefa
    task_data = {"title": "Tarefa original", "done": False}
    create_response = client.post("/tasks", json=task_data)
    task_id = create_response.json()["id"]
    
    # Atualiza apenas o status
    update_data = {"done": True}
    response = client.put(f"/tasks/{task_id}", json=update_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["title"] == task_data["title"]  # Título permanece o mesmo
    assert data["done"] is True


@pytest.mark.parametrize("payload", [{"title": None}, {"done": None}, {"title": "   "}])
def test_update_task_rejects_null_or_blank_fields(client, payload):
    task_id = client.post("/tasks", json={"title": "Tarefa válida"}).json()["id"]
    response = client.put(f"/tasks/{task_id}", json=payload)
    assert response.status_code == 422


def test_update_task_not_found(client):
    """Testa atualização de tarefa inexistente"""
    update_data = {"title": "Não existe", "done": True}
    response = client.put("/tasks/999", json=update_data)
    assert response.status_code == 404


def test_delete_task(client):
    """Testa exclusão de uma tarefa"""
    # Cria uma tarefa
    task_data = {"title": "Tarefa a deletar", "done": False}
    create_response = client.post("/tasks", json=task_data)
    task_id = create_response.json()["id"]
    
    # Deleta a tarefa
    response = client.delete(f"/tasks/{task_id}")
    assert response.status_code == 204
    
    # Verifica se foi deletada
    get_response = client.get(f"/tasks/{task_id}")
    assert get_response.status_code == 404


def test_delete_task_not_found(client):
    """Testa exclusão de tarefa inexistente"""
    response = client.delete("/tasks/999")
    assert response.status_code == 404


def test_task_workflow(client):
    """Testa o fluxo completo: criar → listar → atualizar → deletar"""
    # 1. Criar
    task_data = {"title": "Tarefa workflow", "done": False}
    create_response = client.post("/tasks", json=task_data)
    assert create_response.status_code == 201
    task_id = create_response.json()["id"]
    
    # 2. Listar
    list_response = client.get("/tasks")
    assert len(list_response.json()) == 1
    
    # 3. Atualizar
    update_response = client.put(f"/tasks/{task_id}", json={"done": True})
    assert update_response.status_code == 200
    assert update_response.json()["done"] is True
    
    # 4. Deletar
    delete_response = client.delete(f"/tasks/{task_id}")
    assert delete_response.status_code == 204
    
    # 5. Verificar que está vazio
    final_list = client.get("/tasks")
    assert len(final_list.json()) == 0
