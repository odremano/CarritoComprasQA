FROM python:3.12-slim-bookworm

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=5000

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py tienda.py ./
COPY templates/ ./templates/

# Documentación del puerto por defecto; el runtime puede mapear otro (-e PORT=8080).
EXPOSE 5000

# PORT suele sobrescribirse en plataformas como Coolify/Kubernetes (-e PORT=...).
CMD gunicorn --bind "0.0.0.0:${PORT}" app:app
