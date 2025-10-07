FROM ghcr.io/astral-sh/uv:python3.11-bookworm

WORKDIR /app

# Copy project metadata first for better layer caching
COPY pyproject.toml ./
COPY README.md ./

# Sync dependencies (no source yet for better caching)
RUN uv sync --frozen --no-install-project

# Now copy source and configs and install the project
COPY src ./src
COPY config ./config
COPY entrypoint ./entrypoint

RUN uv sync --frozen

ENV PATH="/app/.venv/bin:${PATH}"
ENV APP_ENV=prod

CMD ["app"]
