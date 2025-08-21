FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY ./app/ /main/

EXPOSE 8000
RUN pip install uvicorn fastapi

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]