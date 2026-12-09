FROM ghcr.io/astral-sh/uv:0.13.10 AS uv

FROM python:3.13-slim-bookworm AS script
WORKDIR /app
COPY script_demo.py .
USER 65532:65532
CMD ["python", "script_demo.py"]

FROM python:3.13-slim-bookworm AS web
COPY --from=uv /uv /usr/local/bin/uv
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev --no-install-project
COPY api.py export_day.py compare_models.py ./
USER 65532:65532
EXPOSE 8000
CMD ["/app/.venv/bin/uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"]
