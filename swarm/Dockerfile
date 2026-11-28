FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates && rm -rf /var/lib/apt/lists/*
WORKDIR /app
RUN pip install --no-cache-dir numpy==2.1.3
COPY fed_server.py fed_client.py entry.py base_model.json ./
COPY clients ./clients
ENV PYTHONUNBUFFERED=1
CMD ["python", "entry.py"]
