FROM python:3.11-slim
RUN apt-get update && apt-get install -y --no-install-recommends git && rm -rf /var/lib/apt/lists/*
WORKDIR /workspace
ARG BASE_COMMIT=UNRESOLVED
RUN git clone https://github.com/pallets/click.git /workspace/click && if [ "$BASE_COMMIT" != UNRESOLVED ]; then git -C /workspace/click checkout --detach "$BASE_COMMIT"; fi && python -m pip install -e /workspace/click pytest
