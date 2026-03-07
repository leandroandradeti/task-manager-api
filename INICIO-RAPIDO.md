# 🚀 GUIA RÁPIDO DE INÍCIO

## ⚡ Start SUPER RÁPIDO (Windows)

### 1. Setup Inicial (só primeira vez)
```bash
setup.bat
```

### 2. Iniciar Servidor
```bash
start.bat
```

### 3. Testar
- **Interface Web**: http://localhost:8000/ (Design moderno com fundo escuro)
- **API Docs**: http://localhost:8000/api

---

## ⚡ Start em 3 Passos (Manual)

### 1. Instalar Dependências
```powershell
# Ativar ambiente virtual
.\venv\Scripts\Activate.ps1

# Instalar pacotes
pip install -r requirements.txt
```

### 2. Rodar a API
```powershell
uvicorn app.main:app --reload
```

### 3. Testar
- **Interface Web**: http://localhost:8000/ (Task Manager com design escuro)
- **API Docs**: http://localhost:8000/api

---

## ✅ Verificar se está tudo OK

### Rodar testes

#### Windows (Rápido)
```bash
test.bat
```

#### Manual
```powershell
pytest tests/ -v
```

**Resultado esperado:**
```
16 tests passed ✅
```

---

## 🎯 Simular o Fluxo DevOps para Apresentação

### 1. Mostrar o Código Funcionando
```powershell
# Terminal 1: Iniciar API
uvicorn app.main:app --reload

# Terminal 2: Criar uma tarefa
Invoke-WebRequest -Uri "http://localhost:8000/tasks" `
  -Method POST `
  -ContentType "application/json" `

#### Windows (Rápido)
```bash
# Build e Run
docker-build.bat

# Parar
docker-stop.bat
```

#### Manual
  -Body '{"title":"Demonstrar DevOps","done":false}'

# Listar tarefas
Invoke-WebRequest -Uri "http://localhost:8000/tasks" | Select-Object -Expand Content
```

### 2. Docker (Opcional)
```powershell
# Build
docker build -t task-manager-api .

# Run
docker run -d -p 8000:8000 task-manager-api

# Testar
curl http://localhost:8000/health
```

### 3. Git + GitHub Actions
```powershell
# Primeiro commit (se ainda não fez)
git add .
git commit -m "feat: Task Manager API com CI/CD"
git push origin main

# Abrir GitHub Actions para mostrar pipeline
```

---

## 📊 O que Mostrar na Apresentação

### Estrutura do Projeto
```
task-manager-api/
├── app/              ← Código da API
│   ├── main.py      ← Endpoints
│   ├── models.py    ← Validações
│   └── database.py  ← Banco de dados
├── tests/           ← Testes automatizados (16 testes)
├── .github/         ← Pipeline CI/CD
│   └── workflows/ci.yml
├── Dockerfile       ← Containerização
└── docker-compose.yml
```

### Fluxo DevOps
```
1. Developer faz commit
   ↓
2. GitHub Actions detecta
   ↓
3. Pipeline executa:
   ✅ Instala dependências
   ✅ Roda testes (16 testes)
   ✅ Faz build Docker
   ✅ Valida qualidade do código
   ↓
4. Se tudo OK → Deploy
```

### Endpoints da API
- `GET /health` - Health check
- `GET /tasks` - Lista tarefas
- `POST /tasks` - Cria tarefa
- `GET /tasks/{id}` - Busca tarefa
- `PUT /tasks/{id}` - Atualiza tarefa
- `DELETE /tasks/{id}` - Deleta tarefa

---

## 🎤 Roteiro de Apresentação

### 1. Introdução (2 min)
> "Criei uma API de gerenciamento de tarefas para demonstrar o fluxo DevOps completo: do código ao deploy automatizado."

### 2. Demo ao Vivo (5 min)
```powershell
# Mostrar Swagger UI
# Criar tarefa pela interface
# Mostrar que funciona
```

### 3. Mostrar Pipeline (3 min)
```powershell
# Fazer pequena alteração
echo "# DevOps Demo" >> README.md

# Commit e push
git add .
git commit -m "docs: Update README"
git push origin main

# Abrir GitHub Actions e mostrar executando
```

### 4. Conclusão (2 min)
> "DevOps automatiza todo o processo: de minutos para fazer commit até deploy. Reduz erros, acelera entregas e permite feedback imediato."

---

## 📈 Métricas para Mencionar

**Sem DevOps:**
- Deploy: 3-7 dias
- Taxa de erro: ~40%
- Correção de bugs: dias

**Com DevOps:**
- Deploy: minutos
- Taxa de erro: <5%
- Correção de bugs: horas

---

## 🔧 Troubleshooting Rápido

### API não inicia?
```powershell
# Verificar se porta 8000 está livre
netstat -ano | findstr :8000

# Se estiver ocupada, matar processo
taskkill /PID <PID> /F
```

### Testes falhando?
```powershell
# Limpar cache
Get-ChildItem -Recurse -Filter __pycache__ | Remove-Item -Recurse -Force

# Reinstalar
pip install -r requirements.txt --force-reinstall
```
🎯 Scripts Disponíveis (Windows)

| Script | O que faz |
|--------|-----------|
| `setup.bat` | Setup inicial completo do projeto |
| `start.bat` | Instala dependências e inicia servidor |
| `test.bat` | Executa todos os testes |
| `docker-build.bat` | Build e execução com Docker |
| `docker-stop.bat` | Para e remove container Docker |
| `clean.bat` | Limpa cache e arquivos temporários |

---

## 
### Docker não funciona?
```powershell
# Verificar se Docker está rodando
docker --version

# Iniciar Docker Desktop (Windows)
```

---

## ✨ Dicas Finais

✅ **Teste tudo antes da apresentação**
✅ **Tenha demonstrações preparadas**
✅ **Mostre o GitHub Actions executando**
✅ **Explique cada etapa do pipeline**
✅ **Relacione com os slides de DevOps**

**Boa sorte! 🎉**
