# Situação técnica

- **Revisão:** 2026-12-29
- **Implantação:** não há ambiente de produção confirmado nem deploy automatizado.
- **Escopo funcional:** interface web e API para uma lista compartilhada de tarefas, persistida em SQLite.

## Validação local

- Python 3.12.16: suíte de testes da API passou; consulte `pytest tests/ -v`.
- Cobertura de código: 99% no módulo `app`.
- Flake8 estrito em `app/`: aprovado.
- JavaScript embutido: verificação sintática aprovada.
- YAML do workflow e do Compose: parse aprovado.
- Docker e execução dos pipelines remotos: não validados neste ambiente.
- Não há suíte de testes end-to-end de navegador configurada.

## Limitações relevantes

- Um único token compartilhado concede acesso de leitura e alteração à lista inteira; não há contas, proprietários, permissões granulares ou isolamento de dados.
- A aplicação não configura TLS; HTTPS precisa ser provido pelo ambiente de implantação.
- O acesso é de mesma origem; CORS está desabilitado.
- SQLite não tem migrações, backup automatizado ou estratégia de alta disponibilidade.
- Não há monitoramento, logging estruturado, rotação de token, limitação de requisições ou implantação de produção.
- O container executa como `root`; deve ser avaliado um usuário sem privilégios junto com as permissões do volume persistente.
- O health check mede disponibilidade HTTP básica; não verifica o banco nem a autenticação.
- As dependências estão fixadas em versões antigas e devem passar por revisão de segurança e atualização antes de publicação.
- A suíte apresenta um aviso de depreciação na integração entre as versões fixadas de Starlette e AnyIO; alinhar essas dependências na próxima atualização.

Consulte [README.md](README.md) para escopo, configuração, endpoints, execução e requisitos externos de CI.
