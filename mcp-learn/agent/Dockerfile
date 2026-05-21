FROM python:3.12-slim-bookworm

WORKDIR /app

COPY agent/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY orchestration/ /app/orchestration/
COPY agent/main.py /app/main.py

ENV PYTHONUNBUFFERED=1

CMD ["python", "main.py"]
