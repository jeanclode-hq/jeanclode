# syntax=docker/dockerfile:1.7
FROM python:3.14-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv
COPY pyproject.toml uv.lock /tmp/deps/
RUN uv export --frozen --no-dev --no-emit-project --project /tmp/deps -o /tmp/deps/requirements.txt \
    && uv pip install --system --no-cache -r /tmp/deps/requirements.txt \
    && rm -rf /tmp/deps /usr/local/bin/uv

WORKDIR /app
COPY proxy.py /app/proxy.py
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh \
    && useradd --system --uid 65532 --no-create-home secproxy

USER 65532:65532

ENTRYPOINT ["/entrypoint.sh"]
