FROM python:3.11-slim

WORKDIR /app

COPY ai_advisory/requirements.txt .
RUN pip install torch==2.2.1+cpu --extra-index-url https://download.pytorch.org/whl/cpu
RUN pip install -r requirements.txt

COPY ai_advisory/app ./app
COPY ai_advisory/data ./data
COPY shared ./shared

EXPOSE 8002

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8002"]
