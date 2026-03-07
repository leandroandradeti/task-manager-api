# 📜 Guia de Scripts Windows (.bat)

Este projeto inclui vários scripts .bat para facilitar o uso no Windows.

---

## 🚀 Scripts Principais

### `setup.bat` - Setup Inicial
**Quando usar:** Primeira vez que clonar o projeto

**O que faz:**
1. ✅ Verifica se Python está instalado
2. ✅ Cria ambiente virtual (venv)
3. ✅ Atualiza pip
4. ✅ Instala todas as dependências

**Como usar:**
```bash
setup.bat
```

**Saída esperada:**
```
[1/3] Python encontrado: Python 3.11.x
[2/3] Criando ambiente virtual...
[3/3] Instalando dependências...
✅ Setup concluído com sucesso!
```

---

### `start.bat` - Iniciar Servidor
**Quando usar:** Sempre que quiser rodar a API

**O que faz:**
1. ✅ Ativa ambiente virtual
2. ✅ Instala/Atualiza dependências do requirements.txt
3. ✅ Inicia servidor uvicorn com hot-reload

**Como usar:**
```bash
start.bat
```

**Saída esperada:**
```
[1/3] Ativando ambiente virtual...
[2/3] Instalando dependências...
[3/3] Iniciando servidor...

Servidor rodando em:
http://localhost:8000

Interface Web:
http://localhost:8000/

API Docs (Swagger):
http://localhost:8000/api

Pressione Ctrl+C para parar
```

**Recursos:**
- ✅ Hot-reload (detecta mudanças no código)
- ✅ Acessível de qualquer dispositivo na rede local
- ✅ Instala dependências automaticamente

---

### `test.bat` - Executar Testes
**Quando usar:** Para validar o código

**O que faz:**
1. ✅ Ativa ambiente virtual
2. ✅ Executa todos os testes com pytest
3. ✅ Mostra cobertura de código

**Como usar:**
```bash
test.bat
```

**Saída esperada:**
```
16 tests passed ✅
Coverage: 95%
```

---

## 🐋 Scripts Docker

### `docker-build.bat` - Build e Run Docker
**Quando usar:** Para executar em container

**O que faz:**
1. ✅ Build da imagem Docker
2. ✅ Inicia container na porta 8000
3. ✅ Mostra comandos úteis

**Como usar:**
```bash
docker-build.bat
```

**Pré-requisitos:**
- Docker Desktop instalado e rodando

---

### `docker-stop.bat` - Parar Docker
**Quando usar:** Para parar o container

**O que faz:**
1. ✅ Para o container `task-api`
2. ✅ Remove o container

**Como usar:**
```bash
docker-stop.bat
```

---

## 🧹 Script de Utilitário

### `clean.bat` - Limpeza
**Quando usar:** Para limpar arquivos temporários

**O que faz:**
1. ✅ Remove `__pycache__`
2. ✅ Remove arquivos `.pyc`
3. ✅ Remove cache de testes (`.pytest_cache`)
4. ✅ Remove banco de dados de teste
5. ✅ Remove relatórios de cobertura

**Como usar:**
```bash
clean.bat
```

**Quando usar:**
- Antes de fazer commit
- Quando tiver problemas de cache
- Para liberar espaço

---

## 🔄 Fluxo de Trabalho Recomendado

### Primeira Vez
```bash
# 1. Setup inicial
setup.bat

# 2. Testar se funciona
test.bat

# 3. Iniciar servidor
start.bat
```

### Desenvolvimento Diário
```bash
# Iniciar servidor (já instala dependências)
start.bat

# Em outro terminal, rodar testes
test.bat
```

### Antes de Apresentar
```bash
# 1. Limpar cache
clean.bat

# 2. Rodar testes
test.bat

# 3. Iniciar servidor
start.bat

# 4. Abrir no navegador
start http://localhost:8000
```

---

## 🐛 Troubleshooting

### Erro: "Python não encontrado"
**Solução:**
1. Instale Python 3.11+
2. Adicione Python ao PATH
3. Reinicie o terminal

### Erro: "Porta 8000 já em uso"
**Solução:**
```bash
# Encontrar processo
netstat -ano | findstr :8000

# Matar processo
taskkill /PID <número> /F
```

### Erro: Docker não funciona
**Solução:**
1. Verifique se Docker Desktop está rodando
2. Execute: `docker --version`
3. Se necessário, reinicie Docker Desktop

### Erro: Testes falhando
**Solução:**
```bash
# Limpar cache
clean.bat

# Reinstalar dependências
pip install -r requirements.txt --force-reinstall

# Rodar testes novamente
test.bat
```

---

## 💡 Dicas

### Executar apenas alguns testes
```bash
# Ativar ambiente
call venv\Scripts\activate.bat

# Testar apenas criação
pytest tests/test_api.py::test_create_task -v
```

### Ver logs em tempo real
```bash
# Para Docker
docker logs -f task-api
```

### Executar em porta diferente
Edite `start.bat` e mude a linha:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
Para:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 5000
```

---

## 📊 Comparação

| Tarefa | Sem .bat | Com .bat |
|--------|----------|----------|
| **Setup** | 5 comandos | `setup.bat` |
| **Iniciar** | 3 comandos | `start.bat` |
| **Testar** | 2 comandos | `test.bat` |
| **Docker** | 4 comandos | `docker-build.bat` |
| **Limpar** | 6+ comandos | `clean.bat` |

**Resultado:** Economia de tempo e menos erros! ⚡

---

## 🎯 Uso na Apresentação

```bash
# 1. Preparar ambiente
clean.bat
setup.bat

# 2. Durante a apresentação
start.bat

# 3. Mostrar testes funcionando
test.bat

# 4. (Opcional) Demonstrar Docker
docker-build.bat
```

---

**Todos os scripts incluem mensagens claras e pausam no final para você ver os resultados!** ✨
