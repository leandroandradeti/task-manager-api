# 🚀 Comandos Rápidos - Task Manager API

## Desenvolvimento Local

### Setup Inicial
```bash
# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
venv\Scripts\activate          # Windows
source venv/bin/activate       # Linux/Mac

# Instalar dependências
pip install -r requirements.txt
```

### Executar API
```bash
# Modo desenvolvimento (com reload)
uvicorn app.main:app --reload

# Modo produção
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Acessar
- Interface Web: http://localhost:8000/ (Task Manager com design moderno)
- API Docs (Swagger): http://localhost:8000/api
- API Docs (ReDoc): http://localhost:8000/api/docs
- Health: http://localhost:8000/health

---

## Testes

```bash
# Rodar todos os testes
pytest tests/ -v

# Com cobertura
pytest tests/ --cov=app --cov-report=html

# Teste específico
pytest tests/test_api.py::test_create_task -v

# Ver relatório de cobertura
start htmlcov/index.html        # Windows
open htmlcov/index.html         # Mac
```

---

## Docker

### Build e Run
```bash
# Build da imagem
docker build -t task-manager-api .

# Executar container
docker run -d -p 8000:8000 --name task-api task-manager-api

# Ver logs
docker logs task-api

# Logs em tempo real
docker logs -f task-api

# Parar e remover
docker stop task-api
docker rm task-api
```

### Docker Compose
```bash
# Iniciar
docker-compose up -d

# Ver logs
docker-compose logs -f

# Parar
docker-compose down

# Rebuild
docker-compose up -d --build
```

---

## Testes da API (curl)

### Health Check
```bash
curl http://localhost:8000/health
```

### Listar Tarefas
```bash
curl http://localhost:8000/tasks
```

### Criar Tarefa
```bash
curl -X POST http://localhost:8000/tasks \
  -H "Content-Type: application/json" \
  -d "{\"title\":\"Estudar DevOps\",\"done\":false}"
```

### Buscar Tarefa
```bash
curl http://localhost:8000/tasks/1
```

### Atualizar Tarefa
```bash
curl -X PUT http://localhost:8000/tasks/1 \
  -H "Content-Type: application/json" \
  -d "{\"title\":\"Estudar DevOps\",\"done\":true}"
```

### Deletar Tarefa
```bash
curl -X DELETE http://localhost:8000/tasks/1
```

---

## PowerShell (Windows)

### Criar Tarefa
```powershell
Invoke-WebRequest -Uri "http://localhost:8000/tasks" `
  -Method POST `
  -ContentType "application/json" `
  -Body '{"title":"Estudar DevOps","done":false}' | Select-Object -Expand Content
```

### Listar Tarefas
```powershell
Invoke-WebRequest -Uri "http://localhost:8000/tasks" | Select-Object -Expand Content
```

---

## Git Workflow

### Primeiro Commit
```bash
git init
git add .
git commit -m "feat: Initial commit - Task Manager API"
git branch -M main
git remote add origin https://github.com/seu-usuario/task-manager-api.git
git push -u origin main
```

### Workflow Feature
```bash
# Criar branch
git checkout -b feature/nova-funcionalidade

# Fazer alterações e commit
git add .
git commit -m "feat: Adiciona nova funcionalidade"

# Push
git push origin feature/nova-funcionalidade

# Criar Pull Request no GitHub
```

### Commits Semânticos
```bash
feat: Nova funcionalidade
fix: Correção de bug
docs: Documentação
test: Adiciona testes
refactor: Refatoração
style: Formatação
chore: Manutenção
```

---

## Linting & Formatação

```bash
# Flake8 (linting)
flake8 app/ tests/

# Black (formatação)
black app/ tests/

# Verificar formatação sem alterar
black app/ tests/ --check
```

---

## Troubleshooting

### Porta 8000 já em uso
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -i :8000
kill -9 <PID>
```

### Limpar cache Python
```bash
# Windows
Get-ChildItem -Recurse -Filter __pycache__ | Remove-Item -Recurse -Force
Get-ChildItem -Recurse -Filter *.pyc | Remove-Item -Force

# Linux/Mac
find . -type d -name __pycache__ -exec rm -rf {} +
find . -type f -name "*.pyc" -delete
```

### Reinstalar dependências
```bash
pip uninstall -r requirements.txt -y
pip install -r requirements.txt
```

---

## Produção

### Variáveis de Ambiente
```bash
# Criar .env
DATABASE_NAME=tasks.db
HOST=0.0.0.0
PORT=8000
LOG_LEVEL=info
```

### Deploy Render
```bash
# Build Command:
pip install -r requirements.txt

# Start Command:
uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

### Deploy Railway
```bash
# Detecta Dockerfile automaticamente
# Só fazer push para o repositório conectado
```

---

## Monitoramento

### Health Check Contínuo
```bash
# Windows
while ($true) { Invoke-WebRequest -Uri "http://localhost:8000/health"; Start-Sleep -Seconds 5 }

# Linux/Mac
watch -n 5 curl http://localhost:8000/health
```

### Logs em Produção
```bash
# Docker
docker logs -f --tail 100 task-api

# Docker Compose
docker-compose logs -f --tail 100
```

---

## Performance

### Teste de Carga (Apache Bench)
```bash
# 1000 requests, 10 concurrent
ab -n 1000 -c 10 http://localhost:8000/tasks
```

### Teste de Carga (wrk)
```bash
wrk -t4 -c100 -d30s http://localhost:8000/tasks
```

---

## Backup & Restore

### Backup do Banco
```bash
# Copiar arquivo SQLite
cp tasks.db tasks_backup_$(date +%Y%m%d).db
```

### Restore
```bash
cp tasks_backup_20260307.db tasks.db
```

---

## Atalhos Úteis

```bash
# Tudo de uma vez: instalar, testar, rodar
pip install -r requirements.txt && pytest tests/ -v && uvicorn app.main:app --reload

# Build Docker e run
docker build -t task-api . && docker run -d -p 8000:8000 --name task-api task-api

# Limpar tudo Docker
docker stop $(docker ps -aq) && docker rm $(docker ps -aq)
```

---

**💡 Dica:** Salve estes comandos no seu terminal favorito ou crie aliases!
