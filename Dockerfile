FROM python:3.13-slim
WORKDIR /app.py
COPY . .
CMD ["python","app.py"]
