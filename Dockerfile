FROM python:3.11-slim

RUN pip install --no-cache-dir poetry

ENV POETRY_VIRTUALENVS_CREATE=false \
    PATH="/root/.local/bin:$PATH"

WORKDIR /app

COPY pyproject.toml poetry.lock* ./

RUN poetry install --no-interaction --no-ansi --no-root

COPY . .

EXPOSE 80

RUN chmod +x "/app/entrypoint.sh"

CMD ["/bin/sh", "-c", "/app/entrypoint.sh"]

