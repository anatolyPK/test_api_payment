FROM python:3.13-slim

CMD ["python"]

WORKDIR /app

COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

COPY pyproject.toml uv.lock ./

RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    curl \
    && uv sync --frozen \
    && apt-get purge -y --auto-remove build-essential \
    && rm -rf /var/lib/apt/lists/*

ENV PYTHONPATH=/app

COPY . .

