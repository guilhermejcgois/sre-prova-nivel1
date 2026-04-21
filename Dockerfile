# Estágio de build: instala dependências com uv
FROM python:3.9-slim AS builder

# Instala o uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /usr/local/bin/

WORKDIR /app

# Copia arquivos de dependências e instala sem o projeto em si
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-install-project --no-dev

# Estágio final: imagem enxuta de produção
FROM python:3.9-slim

WORKDIR /app

# Copia o virtualenv já resolvido do estágio de build
COPY --from=builder /app/.venv /app/.venv

# Copia o código da aplicação
COPY app/ ./app/

# Garante que o venv seja usado
ENV PATH="/app/.venv/bin:$PATH" \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Valores padrão (podem ser sobrescritos em runtime)
ENV APP_PORT=8080 \
    APP_VERSION=1.0.0

EXPOSE 8080

CMD ["python", "app/app.py"]
