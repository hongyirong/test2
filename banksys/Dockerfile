FROM python:3.11-slim

WORKDIR /app

COPY pyproject.toml .

RUN pip install --upgrade pip && pip install -e .

COPY . .

EXPOSE 10010

CMD ["streamlit", "run", "src/backend/app.py", "--server.port=10010", "--server.address=0.0.0.0"]