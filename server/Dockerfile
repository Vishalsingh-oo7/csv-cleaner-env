FROM ghcr.io/meta-pytorch/openenv-base:latest

WORKDIR /app

# Copy everything
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . /app/env

ENV PYTHONPATH=/app/env

EXPOSE 7860

CMD ["uvicorn", "server.app:app", "--host", "0.0.0.0", "--port", "7860"]