FROM python:3.9-slim

WORKDIR /app

COPY SecureWatch/requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY SecureWatch/ ./SecureWatch/

EXPOSE 8000

CMD ["uvicorn", "SecureWatch.main:app", "--host", "0.0.0.0", "--port", "8000"]