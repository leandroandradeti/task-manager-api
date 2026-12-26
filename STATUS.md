# Status do projeto

- **Última revisão:** 2026-12-26
- **Escopo:** verificação documental e dos testes automatizados; não foi feito deploy.

## Situação observada

| Área | Estado verificado |
|---|---|
| API | FastAPI com health check e CRUD de tarefas |
| Inicialização local | `run_demo.py` gera token de sessão e inicia Uvicorn em `127.0.0.1` |
| Autenticação | Token Bearer obrigatório nas rotas `/tasks`; token único compartilhado |
| Interface | HTML/CSS/JavaScript servido pela aplicação; o token não persiste após recarregar |
| Banco de dados | SQLite, tabela criada na inicialização; caminho configurável por `DATABASE_NAME` |
| Testes | 25 testes passaram em Python 3.12.16 nesta revisão |
| Qualidade | Verificação CI-level do flake8 passou; sintaxe JavaScript verificada |
| Containers | Dockerfile e Compose presentes; build/execução Docker não foram validados nesta revisão |
| CI/CD | Workflow GitHub Actions e Jenkinsfile presentes; execução remota não verificada |
| Implantação | Nenhum ambiente de produção foi confirmado |

## Limitações conhecidas

- Um token compartilhado concede acesso à mesma lista para todos os portadores; não há contas nem autorização por proprietário.
- CORS está configurado de forma ampla em `app/main.py`; restrinja as origens ao implantar, se necessário.
- Não foram identificados backups automatizados, logs estruturados, monitoramento externo ou política de rotação de token.
- O repositório não contém changelog, guia de contribuição ou roadmap aprovado.

## Validação executada

- `python -m pytest tests/ -v` — 25 testes passaram.
- Verificação do flake8 usada pelo CI — passou.
- `node --check` sobre o JavaScript embutido em `static/index.html` — passou.

Para instalação, configuração e detalhes técnicos, consulte o [README principal](README.md).
