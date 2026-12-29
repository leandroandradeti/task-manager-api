# Build stage
FROM python:3.11-slim as builder

WORKDIR /app

# Instala dependências de build
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copia e instala dependências
COPY requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt

# Runtime stage
FROM python:3.11-slim

WORKDIR /app

# Copia dependências instaladas do stage anterior
COPY --from=builder /root/.local /root/.local

# Copia o código da aplicação
COPY app/ ./app/
COPY static/ ./static/

# Cria diretório para o banco de dados
RUN mkdir -p /app/data

# Atualiza PATH
ENV PATH=/root/.local/bin:$PATH

# Variáveis de ambiente
ENV PYTHONUNBUFFERED=1
ENV DATABASE_NAME=/app/data/tasks.db

# Expõe a porta
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')" || exit 1

# Comando para iniciar a aplicação
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
