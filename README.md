# Task Manager API

> API REST e interface web simples para criar, consultar, atualizar e remover tarefas.

[![CI/CD](https://github.com/leandroandradeti/task-manager-api/actions/workflows/ci.yml/badge.svg)](https://github.com/leandroandradeti/task-manager-api/actions)
[![Python 3.11](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109.0-009688.svg?logo=fastapi)](https://fastapi.tiangolo.com)
[![MIT License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

![Prévia da interface do Task Manager](assets/task-manager-preview.png)

| Informação | Detalhe |
|---|---|
| Versão declarada pela API | 1.0.0 |
| Revisão desta documentação | 2026-12-26 |
| Situação | API, interface, testes e pipeline presentes no repositório |
| Limitação importante | Um único token compartilhado; não há separação de tarefas por usuário |

> Esta documentação descreve o código e a configuração presentes no repositório. O projeto não comprova um deploy de produção. Configure `TASK_API_TOKEN` antes de usar as rotas de tarefas; proteja o tráfego com HTTPS no ambiente de implantação.

## Conteúdo

- [Parte A — Apresentação](#parte-a--apresentação-do-projeto)
- [Parte B — Funcionalidades](#parte-b--documentação-funcional)
- [Parte C — Implementação](#parte-c--documentação-técnica)
- [Parte D — Uso e operação](#parte-d--instalação-operação-e-manutenção)
- [Parte E — Governança](#parte-e--governança-e-referências)

---

## Parte A — Apresentação do projeto

### A.1 Identidade e tecnologias

O Task Manager API é um projeto demonstrativo de CRUD de tarefas. Utiliza Python 3.11, FastAPI, Pydantic, SQLite, HTML/CSS/JavaScript sem framework, pytest, Docker e GitHub Actions.

### A.2 Resumo executivo

A aplicação serve uma interface web na raiz e uma API JSON. Os dados ficam em SQLite. As operações de tarefas exigem um token Bearer configurado no ambiente; o health check permanece público.

### A.3 Preview

A captura acima mostra a interface web com tarefas de exemplo. A aplicação serve a interface em `/` quando está em execução.

### A.4 Características principais

- CRUD de tarefas com validação Pydantic.
- Interface web com filtros por estado e contadores.
- Autenticação Bearer com `TASK_API_TOKEN`.
- SQLite inicializado pela aplicação.
- Testes automatizados e workflow de CI.
- Execução local ou em container.

## Parte B — Documentação funcional

### 1. Identificação do projeto

- **Nome:** Task Manager API
- **Repositório:** [leandroandradeti/task-manager-api](https://github.com/leandroandradeti/task-manager-api)
- **Versão declarada:** `1.0.0` em `app/main.py`.

### 2. Visão geral

Uma aplicação de gerenciamento de tarefas com backend FastAPI, frontend estático e armazenamento SQLite. O projeto também demonstra testes, containerização e automação de CI.

### 3. Problema que o sistema resolve

Permite registrar tarefas simples, acompanhar se foram concluídas e removê-las. Não foi identificada uma finalidade corporativa ou um domínio de negócio além desse gerenciamento básico.

### 4. Escopo e público-alvo

O escopo implementado é uma lista compartilhada de tarefas acessível a quem possui o token configurado. O repositório se apresenta como demonstração técnica/DevOps; não identifica grupos de usuários específicos.

### 5. Módulos e funcionalidades

| Módulo | Responsabilidade |
|---|---|
| `app/main.py` | Aplicação FastAPI, autenticação, rotas e arquivos estáticos |
| `app/models.py` | Schemas de entrada e saída e validação |
| `app/database.py` | Conexão SQLite e criação da tabela |
| `static/index.html` | Interface web e chamadas à API |
| `tests/test_api.py` | Testes de endpoints e fluxo CRUD |

### 6. Tipos de operações

Criar (`POST`), listar e consultar (`GET`), atualizar (`PUT`) e excluir (`DELETE`) tarefas. O endpoint `/health` informa a disponibilidade básica do serviço.

### 7. Fluxos operacionais

1. Configure `TASK_API_TOKEN` e inicie o serviço.
2. Abra a interface em `/` e informe o mesmo token.
3. Crie, filtre, conclua ou remova tarefas.
4. A interface envia as operações à API; os dados são armazenados no SQLite.

### 8. Regras de negócio

- O título deve conter de 1 a 200 caracteres.
- O estado `done` é booleano e, na criação, assume `false` se omitido.
- A atualização altera apenas os campos enviados.
- Uma tarefa inexistente retorna `404`.
- As tarefas pertencem a uma lista compartilhada; não há proprietário por tarefa.

### 9. Aprovações e responsabilidades

Não se aplica ao fluxo atual. Não foram identificados papéis de aprovação ou processos organizacionais.

### 10. Status e ciclo de vida

Uma tarefa tem o estado booleano `done`, alternado entre pendente e concluída. Não há outros estados, histórico de alterações ou arquivamento implementados.

### 11. Perfis e permissões

Não há contas, perfis ou autorização por usuário. Todas as pessoas com o token Bearer válido podem acessar e alterar a lista compartilhada.

### 12. Notificações e comunicações

Não foram identificadas notificações por e-mail, push ou serviços de mensagens.

### 13. Consultas e relatórios

A API oferece listagem e consulta por ID. A interface mostra contagens e filtros locais; não há exportação ou relatórios persistentes.

### 14. Situação atual do projeto

O código inclui API, frontend, SQLite, testes, Docker e configuração de CI. O repositório não comprova um ambiente publicado. O estado técnico resumido está em [STATUS.md](STATUS.md).

## Parte C — Documentação técnica

### 15. Arquitetura geral

```text
Navegador
  └── FastAPI
       ├── / e /static → interface HTML/CSS/JavaScript
       ├── /health → health check público
       └── /tasks → API protegida por Bearer token
            └── SQLite (arquivo configurado por DATABASE_NAME)
```

### 16. Stack tecnológica

- Python 3.11 e FastAPI 0.109.0.
- Pydantic 2.6.0 para validação.
- SQLite via biblioteca padrão `sqlite3`.
- HTML, CSS e JavaScript nativos no frontend.
- pytest, pytest-cov, httpx, flake8 e Black.
- Docker, Docker Compose, GitHub Actions; há também um `Jenkinsfile`.

As versões de dependências Python estão fixadas em [requirements.txt](requirements.txt). A imagem Docker usa `python:3.11-slim`.

### 17. Estrutura de diretórios

```text
.
├── app/
│   ├── database.py
│   ├── main.py
│   └── models.py
├── static/
│   └── index.html
├── tests/
│   └── test_api.py
├── run_demo.py
├── .github/workflows/ci.yml
├── Dockerfile
├── docker-compose.yml
├── Jenkinsfile
├── requirements.txt
├── README.md
└── STATUS.md
```

### 18. Frontend

`static/index.html` contém a interface e não utiliza framework JavaScript. O token digitado é mantido somente em memória na página. Títulos de tarefas são inseridos com `textContent`, não como HTML.

### 19. Backend

`app/main.py` configura FastAPI, serve a interface, expõe o health check e implementa as rotas CRUD. As operações de banco estão em `app/database.py`; os schemas de tarefa, em `app/models.py`.

### 20. Rotas e endpoints

| Método | Rota | Autenticação | Resultado |
|---|---|---|---|
| `GET` | `/health` | Não | Estado básico do serviço |
| `GET` | `/tasks` | Bearer | Lista tarefas |
| `GET` | `/tasks/{task_id}` | Bearer | Consulta uma tarefa |
| `POST` | `/tasks` | Bearer | Cria tarefa (`201`) |
| `PUT` | `/tasks/{task_id}` | Bearer | Atualiza tarefa |
| `DELETE` | `/tasks/{task_id}` | Bearer | Remove tarefa (`204`) |

A documentação interativa do FastAPI fica em `/api`; ReDoc fica em `/api/docs`. Todas as rotas `/tasks` respondem `401` sem token válido e `503` quando `TASK_API_TOKEN` não está configurado.

### 21. Banco de dados

SQLite cria automaticamente a tabela `tasks` na inicialização:

| Campo | Tipo/uso |
|---|---|
| `id` | Chave primária inteira autoincrementada |
| `title` | Texto obrigatório |
| `done` | Booleano, padrão `false` |
| `created_at` | Data/hora, padrão `CURRENT_TIMESTAMP` |

O caminho é definido por `DATABASE_NAME`; o padrão é `tasks.db`. Não foi identificada ferramenta de migração ou esquema de backup automatizado.

### 22. Segurança

- A API usa um segredo Bearer compartilhado, comparado em tempo constante.
- Não há contas, isolamento por usuário, rotação de token ou gerenciamento de sessão.
- Sem `TASK_API_TOKEN`, o acesso às rotas de tarefas falha fechado com `503`.
- A configuração CORS atual permite origens e métodos amplos; restrinja-a se a implantação exigir acesso cross-origin.
- O repositório não configura TLS; use HTTPS no ambiente publicado e não armazene o token no código ou no controle de versão.

### 23. Autenticação e autorização

Configure `TASK_API_TOKEN` no processo da API. Envie `Authorization: Bearer <token>` em cada requisição `/tasks`. O mesmo token concede as mesmas operações sobre todas as tarefas; não existem permissões granulares.

### 24. Variáveis de ambiente

| Variável | Obrigatória | Descrição |
|---|---|---|
| `TASK_API_TOKEN` | Sim para usar `/tasks` | Token Bearer; sem ele as rotas respondem `503` |
| `DATABASE_NAME` | Não | Caminho do banco SQLite; padrão `tasks.db` |

Docker Compose exige `TASK_API_TOKEN` no ambiente do host.

### 25. Dependências e ferramentas

As dependências de execução e desenvolvimento estão em `requirements.txt`. Python 3.11+, `pip` e, para execução containerizada, Docker com Compose são necessários.

### 26. Integrações

O workflow de GitHub Actions executa testes e constrói a imagem em pushes para `main`. As referências a `secrets.DOCKER_USERNAME` e `secrets.DOCKER_PASSWORD` no workflow são variáveis do GitHub Actions; não são valores armazenados no código. Não foi identificada integração externa de negócio.

### 27. Logs e monitoramento

Não foi identificado logging estruturado, tracing ou monitoramento externo. Uvicorn e Docker fornecem saída de processo; `/health` e o health check do container verificam disponibilidade básica.

### 28. Testes e qualidade

Execute `pytest tests/ -v`. Os testes cobrem health check, autenticação, validação, operações CRUD, erros e fluxo completo. A última execução nesta tarefa passou **25 testes**. O workflow executa pytest-cov e flake8; a configuração do workflow permite que a etapa de lint continue mesmo com falhas.

### 29. Decisões técnicas e limitações

- SQLite mantém a instalação simples; não há configuração de banco cliente/servidor.
- A API e o frontend usam um token compartilhado, sem modelo de usuário.
- A interface não persiste o token após recarregar a página.
- Não foram encontrados documentos de decisões de arquitetura (ADR).

## Parte D — Instalação, operação e manutenção

### 30. Pré-requisitos

- Python 3.11 ou superior e `pip`, ou Docker/Compose.
- Para testes locais, `run_demo.py` gera um token temporário automaticamente.

### 31. Instalação local

Clone o repositório e instale as dependências:

```powershell
git clone https://github.com/leandroandradeti/task-manager-api.git
cd task-manager-api
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

No Bash, ative com `source .venv/bin/activate`.

### 32. Configuração inicial

Para testes locais, o launcher `run_demo.py` gera um token temporário de forma
segura e inicia a API já configurada com ele. Não é necessário criar o token à mão.
Para outras formas de implantação, configure `TASK_API_TOKEN` como segredo no
ambiente do processo. Defina `DATABASE_NAME` somente se quiser outro caminho para
o arquivo SQLite.

### 33. Primeiro acesso

Execute `python run_demo.py` e copie o token exibido no terminal. Abra
`http://127.0.0.1:8000/` e informe o token no campo de acesso. O token vale apenas
enquanto esse processo estiver rodando e precisa ser informado novamente depois
de recarregar a página.

### 34. Execução e utilização

Com as dependências instaladas, inicie o ambiente local com:

```bash
python run_demo.py
```

Se a porta `8000` já estiver ocupada, selecione outra, por exemplo `python run_demo.py --port 8001`.
O servidor de demonstração escuta apenas em `127.0.0.1`, não na rede.

Links locais: interface `/`, Swagger `/api`, ReDoc `/api/docs` e health check `/health`.

### 35. Comandos operacionais

```powershell
# Testes
pytest tests/ -v

# Testes com cobertura
pytest tests/ --cov=app --cov-report=term-missing

# Iniciar API local com token temporário automático
python run_demo.py
```

Exemplo de chamada autenticada:

```powershell
curl.exe -H "Authorization: Bearer <TOKEN_MOSTRADO_NO_TERMINAL>" http://127.0.0.1:8000/tasks
```

### 36. Guia de utilização da API

Para criar uma tarefa, envie `POST /tasks` com JSON, por exemplo `{"title":"Revisar documentação","done":false}`. Use `PUT /tasks/{task_id}` para atualizar, `GET` para consultar e `DELETE` para remover. Inclua o cabeçalho Bearer em cada operação.

### 37. Infraestrutura e implantação

Docker Compose publica a porta `8000`, persiste dados em `./data` e configura `DATABASE_NAME=/app/data/tasks.db`. No PowerShell:

```powershell
$env:TASK_API_TOKEN = (python -c "import secrets; print(secrets.token_urlsafe(32))")
docker compose up -d
```

Para parar, execute `docker compose down`. A imagem isolada também requer a variável no host:

```powershell
docker build -t task-manager-api .
docker run -d -p 8000:8000 --env TASK_API_TOKEN --name task-api task-manager-api
```

### 38. Manutenção e sustentação

Faça backup do arquivo SQLite com a aplicação parada ou usando procedimento consistente para SQLite. Atualizações de dependência devem ser refletidas em `requirements.txt` e validadas pelos testes. Não há rotina automatizada de backup ou política de rotação de token documentada.

### 39. Troubleshooting

| Sintoma | Causa provável | Ação |
|---|---|---|
| `503` nas rotas `/tasks` | `TASK_API_TOKEN` ausente no processo da API | Configure a variável e reinicie o serviço |
| `401` nas rotas `/tasks` | Token ausente ou diferente | Informe o token correto na interface/cabeçalho |
| Erro de conexão | Servidor parado ou endereço/porta incorretos | Verifique Uvicorn, Docker e `/health` |
| Docker Compose não inicia | Token não definido no ambiente do host | Defina `TASK_API_TOKEN` antes de `docker compose up` |
| Dados não aparecem | Banco configurado em caminho diferente | Confira `DATABASE_NAME` e o volume montado |

### 40. FAQ

**O health check precisa do token?** Não. `/health` é público; apenas as rotas `/tasks` exigem autenticação.

**Cada usuário tem sua própria lista?** Não. Todos os portadores do token compartilham as mesmas tarefas.

**O token fica salvo no navegador?** Não. Ele permanece em memória até a página ser fechada ou recarregada.

## Parte E — Governança e referências

### 41. Pendências e melhorias futuras

- Considerar identidade individual e autorização por proprietário caso o produto passe a suportar múltiplos usuários.
- Restringir CORS ao conjunto de origens necessário em implantação.
- Definir política de rotação de token, backup e monitoramento.
- Avaliar banco de dados cliente/servidor se os requisitos de escala e concorrência mudarem.

Esses itens são recomendações; não estão implementados.

### 42. Roadmap e evolução

Não foi identificado roadmap versionado ou planejamento aprovado. As melhorias da seção anterior não representam compromissos de entrega.

### 43. Versionamento

A aplicação declara versão `1.0.0`. Não foi identificada uma política formal de versionamento de API ou de releases.

### 44. Changelog

Não há arquivo de changelog no repositório. O histórico de alterações está no Git.

### 45. Contribuição

Não foi encontrado guia `CONTRIBUTING`. Recomenda-se manter alterações focadas, atualizar esta documentação quando o comportamento mudar e executar `pytest tests/ -v`.

### 46. Licença

O repositório inclui [LICENSE](LICENSE), com licença MIT.

### 47. Responsáveis e contatos

O README anterior continha um contato não validado. Responsável técnico e canal de suporte oficial não foram confirmados neste repositório.

### 48. Documentação e referências

- [STATUS.md](STATUS.md) — resumo atual de componentes e validações.
- [FastAPI](https://fastapi.tiangolo.com/) — framework e documentação interativa.
- [GitHub Actions workflow](.github/workflows/ci.yml) — automação de CI.
- [Dockerfile](Dockerfile) e [docker-compose.yml](docker-compose.yml) — execução em containers.
