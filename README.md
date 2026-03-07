# 📋 Task Manager API

> **Projeto de demonstração DevOps** - CRUD simples de tarefas com pipeline CI/CD completo

[![CI/CD Pipeline](https://github.com/drk7z/task-manager-api/actions/workflows/ci.yml/badge.svg)](https://github.com/drk7z/task-manager-api/actions)
[![Python 3.11](https://img.shields.io/badge/python-3.11-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109.0-009688.svg?logo=fastapi)](https://fastapi.tiangolo.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## 🎯 Objetivo do Projeto

Este projeto demonstra o **fluxo DevOps completo** na prática:

```
Código → Versionamento → CI → Testes → Build → Deploy
```

Desenvolvido para atividade acadêmica de DevOps, apresenta:
- ✅ API RESTful funcional
- ✅ Interface web moderna com design profissional
- ✅ Testes automatizados
- ✅ Pipeline CI/CD
- ✅ Containerização Docker
- ✅ Documentação interativa

---

## 🚀 Tecnologias & Ferramentas

### Backend
- **Python 3.11** - Linguagem de programação
- **FastAPI** - Framework web moderno e rápido
- **SQLite** - Banco de dados leve
- **Pydantic** - Validação de dados

### DevOps
- **Git/GitHub** - Versionamento de código
- **GitHub Actions** - Pipeline CI/CD
- **Docker** - Containerização
- **pytest** - Testes automatizados
- **flake8** - Linting e qualidade de código

---

## 📁 Estrutura do Projeto

```
task-manager-api/
│
├── app/
│   ├── __init__.py
│   ├── main.py          # API FastAPI e endpoints
│   ├── models.py        # Schemas Pydantic
│   └── database.py      # Conexão SQLite
│
├── tests/
│   ├── __init__.py
│   └── test_api.py      # Testes automatizados
│
├── .github/
│   └── workflows/
│       └── ci.yml       # Pipeline CI/CD
│
├── requirements.txt     # Dependências Python
├── Dockerfile          # Imagem Docker
├── docker-compose.yml  # Orquestração
└── README.md           # Este arquivo
```

---

## 🔧 Instalação e Uso

### Pré-requisitos
- Python 3.11+
- pip
- Docker (opcional)

### 1️⃣ Instalação Local

#### Windows (Método Rápido)
```bash
# Setup inicial (só precisa fazer uma vez)
setup.bat

# Iniciar servidor
start.bat
```

#### Instalação Manual
```bash
# Clone o repositório
git clone https://github.com/seu-usuario/task-manager-api.git
cd task-manager-api

# Crie um ambiente virtual
python -m venv venv

# Ative o ambiente virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instale as dependências
pip install -r requirements.txt
```

### 2️⃣ Executar a API

#### Windows
```bash
# Método rápido (instala dependências automaticamente)
start.bat
```

#### Manual
```bash
# Inicie o servidor
uvicorn app.main:app --reload

# A API estará disponível em:
# http://localhost:8000
```

### 3️⃣ Acessar Interface Web

Após iniciar a API, acesse:
- **Interface Task Manager**: http://localhost:8000/ (Interface web moderna com fundo escuro)
- **API Docs (Swagger)**: http://localhost:8000/api
- **API Docs (ReDoc)**: http://localhost:8000/api/docs

### 4️⃣ Executar Testes

#### Windows
```bash
# Método rápido
test.bat
```

#### Manual
```bash
# Rodar todos os testes
pytest tests/ -v

# Com cobertura de código
pytest tests/ --cov=app --cov-report=html
```

---

## 🐋 Docker

### Executar com Docker

```bash
# Build da imagem
docker build -t task-manager-api .

# Executar container
docker run -d -p 8000:8000 --name task-api task-manager-api

# Verificar logs
docker logs task-api

# Parar container
docker stop task-api
docker rm task-api
```

### Variáveis de Ambiente

| Variável | Padrão | Descrição |
|----------|--------|-----------|
| `DATABASE_NAME` | `tasks.db` | Caminho do arquivo SQLite. No Docker, use `/app/data/tasks.db` e monte um volume para persistência. |
| `PYTHONUNBUFFERED` | `1` | Garante que os logs do Python apareçam em tempo real no Docker. |

**Porta:** A API escuta na porta **8000**. Ao executar com `docker run`, use `-p 8000:8000` para mapear a porta do container para o host. Para usar uma porta diferente no host, ex.: `-p 9000:8000`.

### Executar com Docker Compose

```bash
# Iniciar serviços
docker-compose up -d

# Ver logs
docker-compose logs -f

# Parar serviços
docker-compose down
```

### Scripts Auxiliares (Windows)

O projeto inclui arquivos .bat para facilitar o uso:

| Script | Descrição |
|--------|-----------|
| `setup.bat` | Setup inicial do projeto |
| `start.bat` | Inicia o servidor (instala dependências automaticamente) |
| `test.bat` | Executa os testes |
| `docker-build.bat` | Build e execução do Docker |
| `docker-stop.bat` | Para e remove o container |
| `clean.bat` | Limpa cache e arquivos temporários |

---

## 📡 API Endpoints

### Health Check
```http
GET /health
```

### Tarefas

#### Listar todas as tarefas
```http
GET /tasks
```

**Resposta:** `200 OK`
```json
[
  {
    "id": 1,
    "title": "Estudar DevOps",
    "done": false,
    "created_at": "2026-03-07T10:30:00"
  }
]
```

#### Buscar tarefa específica
```http
GET /tasks/{task_id}
```

#### Criar nova tarefa
```http
POST /tasks
Content-Type: application/json

{
  "title": "Estudar DevOps",
  "done": false
}
```

**Resposta:** `201 Created`

#### Atualizar tarefa
```http
PUT /tasks/{task_id}
Content-Type: application/json

{
  "title": "Estudar DevOps - Completo",
  "done": true
}
```

#### Deletar tarefa
```http
DELETE /tasks/{task_id}
```

**Resposta:** `204 No Content`

---

## 🔄 Pipeline CI/CD

O projeto possui pipelines automatizados com **GitHub Actions** e opcionalmente **Jenkins**:

### GitHub Actions (Configurado)

Pipeline executa automaticamente a cada push:

**Stages do Pipeline:**

1. **Test & Quality Check**
   - ✅ Checkout do código
   - ✅ Setup do ambiente Python
   - ✅ Instalação de dependências
   - ✅ Lint com flake8
   - ✅ Testes com pytest
   - ✅ Cobertura de código

2. **Build**
   - ✅ Build da imagem Docker
   - ✅ Teste do container
   - ✅ Push para Docker Hub (opcional)

3. **Deploy (Simulação)**
   - ✅ Preparação para deploy
   - ✅ Validação final[.github/workflows/ci.yml](.github/workflows/ci.yml)

### Jenkins (Opcional)

O projeto também inclui um [Jenkinsfile](Jenkinsfile) para uso com Jenkins.

**Setup Jenkins:** Ver [JENKINS-SETUP.md](JENKINS-SETUP.md)

**Diferenças:**
| Aspecto | GitHub Actions | Jenkins |
|---------|----------------|---------|
| **Setup** | Imediato | Requer servidor |
| **Custo** | Grátis (limites) | Infraestrutura própria |
| **Controle** | Limitado | Total |
| **Ideal para** | Projetos modernos | Empresas com infra |

### Visualizar Pipeline

Veja os workflows em: `.github/workflows/ci.yml`

---

## 📊 Testes

O projeto possui **cobertura completa** de testes:

- ✅ Health check
- ✅ CRUD completo de tarefas
- ✅ Validações de entrada
- ✅ Casos de erro (404, 422)
- ✅ Fluxo de trabalho completo

**Executar testes:**
```bash
pytest tests/ -v --cov=app
```

---

## 🚀 Opções de Deploy

### 1. Render.com
```bash
# Build Command:
pip install -r requirements.txt

# Start Command:
uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

### 2. Railway.app
```bash
# Detecta automaticamente o Dockerfile
# Deploy em 1 clique
```

### 3. Heroku
```bash
# Adicione Procfile:
web: uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

### 4. Docker em servidor
```bash
# Pull e execute
docker pull seu-usuario/task-manager-api
docker run -d -p 80:8000 seu-usuario/task-manager-api
```

---

## 📈 Melhorias Futuras

- [ ] Autenticação JWT
- [ ] PostgreSQL em produção
- [ ] Rate limiting
- [ ] Cache com Redis
- [ ] Logs estruturados
- [ ] Monitoramento (Prometheus/Grafana)
- [ ] Frontend React/Vue

---

## 👥 Apresentação para o Professor

### Parte 1: O Problema
> "Sistemas complexos precisam de deploy confiável e rápido"

### Parte 2: A Solução DevOps
> "Automatizamos todo o fluxo: do código ao deploy"

### Parte 3: Demonstração

**Fluxo completo:**
```
1. Developer faz commit
   ↓
2. GitHub recebe o push
   ↓
3. GitHub Actions executa:
   - Instala dependências
   - Roda testes
   - Valida código
   - Build Docker
   ↓
4. Se tudo OK → Deploy automático
   ↓
5. API rodando em produção
```

**Benefícios demonstrados:**
- ✅ Redução de erros humanos
- ✅ Deploy rápido e confiável
- ✅ Feedback imediato sobre problemas
- ✅ Padronização do processo

---

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

---

## 👨‍💻 Autor

**Seu Nome**
- GitHub: [@seu-usuario](https://github.com/seu-usuario)
- Email: seu.email@example.com

---

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para:

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

---

<div align="center">

**⭐ Se este projeto te ajudou, deixe uma estrela!**

Feito com ❤️ para demonstração de DevOps

</div>
