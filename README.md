# Task Manager API

Aplicação web e API REST para manter uma lista compartilhada de tarefas. A interface é servida pela própria API; os dados são armazenados em SQLite.

## Escopo

- Criar, listar, consultar, atualizar e excluir tarefas.
- Marcar tarefas como pendentes ou concluídas e filtrar a lista na interface.
- Validar títulos com até 200 caracteres; espaços nas extremidades são removidos.
- Proteger as rotas de tarefas com um token Bearer.

Todas as pessoas com o mesmo token acessam a mesma lista. O sistema não possui contas, separação de dados por usuário, notificações, integrações de negócio ou implantação de produção configurada.

## Componentes

```text
app/main.py       API FastAPI, autenticação e rotas
app/models.py     Validação e schemas
app/database.py   Persistência SQLite
static/           Interface HTML, CSS e JavaScript
tests/            Testes automatizados da API
run_local.py      Inicialização local com token temporário
```

## Requisitos

- Python 3.11 ou superior e as dependências fixadas em `requirements.txt`.
- Docker Compose, opcional, para execução em container.

Não há serviços externos de negócio. O armazenamento é local em SQLite; o pipeline não publica imagens nem realiza deploy.

O workflow de CI depende de GitHub Actions e de um runner Linux para compilar e testar a imagem. O `Jenkinsfile` é opcional e requer um agente Jenkins com os plugins Docker Pipeline, JUnit, HTML Publisher e Workspace Cleanup. Não há upload de cobertura nem envio de dados a serviços externos configurados pelo projeto.

## Uso local

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python run_local.py
```

O launcher cria um token aleatório para o processo atual e inicia o serviço somente em `127.0.0.1`. Copie o token impresso no terminal e informe-o na interface em `http://127.0.0.1:8000/`. O token não é salvo no navegador e muda ao reiniciar o processo. Para escolher outra porta, use `python run_local.py --port 8001`.

Para executar a API diretamente, configure `TASK_API_TOKEN` antes de iniciar Uvicorn:

```powershell
$env:TASK_API_TOKEN = (python -c "import secrets; print(secrets.token_urlsafe(32))")
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

`DATABASE_NAME` seleciona o caminho do banco; por padrão, é `tasks.db` no diretório de trabalho. O diretório precisa permitir escrita pelo processo.

## API

| Método | Rota | Acesso | Resultado |
|---|---|---|---|
| `GET` | `/health` | Público | Verificação básica de disponibilidade |
| `GET` | `/tasks` | Bearer | Lista tarefas |
| `GET` | `/tasks/{task_id}` | Bearer | Consulta uma tarefa |
| `POST` | `/tasks` | Bearer | Cria uma tarefa (`201`) |
| `PUT` | `/tasks/{task_id}` | Bearer | Atualiza os campos enviados |
| `DELETE` | `/tasks/{task_id}` | Bearer | Exclui uma tarefa (`204`) |

Envie `Authorization: Bearer <token>` nas rotas protegidas. Sem token configurado, essas rotas respondem `503`; token ausente ou inválido resulta em `401`. Dados inválidos resultam em `422`, e IDs inexistentes em `404`. A documentação OpenAPI está em `/api` e ReDoc em `/api/docs`.

## Container

O Compose exige um token definido no ambiente do host e persiste o banco em `./data`:

```powershell
$env:TASK_API_TOKEN = (python -c "import secrets; print(secrets.token_urlsafe(32))")
docker compose up --build
```

O container serve a interface e a API na porta `8000`. O health check verifica `/health`; esse endpoint confirma disponibilidade HTTP, mas não verifica autenticação nem a integridade do banco.

## Segurança e operação

- Use HTTPS e um segredo forte no ambiente publicado; não coloque tokens no código, na imagem ou no controle de versão.
- O token é compartilhado e concede acesso de leitura e alteração a toda a lista. Não há autorização por proprietário ou gestão de usuários.
- A interface e a API são de mesma origem. CORS não está habilitado; integrações em outros domínios exigem uma política de origens explicitamente definida antes da implantação.
- O SQLite não tem migrações, backup automatizado ou estratégia de alta disponibilidade configurados.
- Não há logging estruturado, monitoramento externo ou implantação de produção neste repositório.

## Testes e automação

```powershell
python -m pytest tests/ -v
python -m flake8 app/ --count --max-complexity=10 --max-line-length=127 --statistics
```

O workflow do GitHub Actions executa testes, verificações de lint e build/teste básico da imagem em pushes para `main`. O `Jenkinsfile` contém etapas de validação e build; nenhuma automação faz deploy.
