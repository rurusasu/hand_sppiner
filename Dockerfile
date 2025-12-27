FROM python:3.14.2-alpine3.23

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

COPY src/ ./src/

ENTRYPOINT ["python", "-u", "src/spinner_thread.py"]