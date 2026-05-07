# Build stage
FROM python:3.11 as builder

WORKDIR /app

# Copia e instala dependências
COPY requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt

# Runtime stage
FROM python:3.11

WORKDIR /app

# Copia dependências instaladas do stage anterior
COPY --from=builder /root/.local /root/.local

# Copia o código da aplicação
COPY app/ ./app/

# Copia arquivos estáticos (frontend)
COPY static/ ./static/

# Cria diretório para o banco de dados
RUN mkdir -p /app/data

# Atualiza PATH
ENV PATH=/root/.local/bin:$PATH

# Variáveis de ambiente
# PYTHONUNBUFFERED=1 garante que os logs apareçam em tempo real
ENV PYTHONUNBUFFERED=1
# DATABASE_NAME define o caminho do arquivo SQLite
# Padrão: /app/data/tasks.db (persistido via volume)
ENV DATABASE_NAME=/app/data/tasks.db

# Expõe a porta da aplicação
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')" || exit 1

# Comando para iniciar a aplicação
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
