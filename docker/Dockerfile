# Build context: the repository root; .dockerignore lets only tracked source through.
# No key, no .env, no reference PDF. The models and the text corpus are gitignored and are
# mounted at run time (docker-compose.stack.yml).
FROM python:3.13-slim AS base
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1
WORKDIR /app
RUN useradd --system --uid 10001 app

FROM base AS api
COPY docker/requirements-api.txt /tmp/requirements.txt
RUN pip install -r /tmp/requirements.txt && rm /tmp/requirements.txt
COPY config.py tracing.py ./
COPY api api
COPY answering answering
COPY planner planner
COPY db db
COPY rag3 rag3
COPY core core
COPY rag/llm_client.py rag/
COPY models/MANIFEST.json models/
COPY data/text_corpus/manifest.json data/text_corpus/
COPY views/data/raw views/data/raw
ARG GIT_COMMIT=""
ENV FLOATCHAT_COMMIT=$GIT_COMMIT FLOATCHAT_LLM=mock
USER app
EXPOSE 8100
CMD ["python", "-m", "uvicorn", "api.app:app", "--host", "0.0.0.0", "--port", "8100", "--no-proxy-headers"]

FROM base AS ui
COPY docker/requirements-ui.txt /tmp/requirements.txt
RUN pip install -r /tmp/requirements.txt && rm /tmp/requirements.txt
COPY app.py ./
COPY components components
COPY core core
COPY views/*.py views/
COPY views/data/processed/profiles_all.parquet views/data/processed/measurements_all.parquet views/data/processed/
USER app
ENV HOME=/tmp
EXPOSE 8501
CMD ["python", "-m", "streamlit", "run", "app.py", "--server.headless", "true", \
     "--server.address", "0.0.0.0", "--server.port", "8501", "--browser.gatherUsageStats", "false"]
