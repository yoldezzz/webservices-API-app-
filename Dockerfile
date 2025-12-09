FROM python:3.10-slim
EXPOSE 5000
WORKDIR /app
COPY requirements.txt  .
RUN pip install -r requirements.txt 
COPY . .
ENV FLASK_APP=venv/app.py \
    FLASK_RUN_HOST=0.0.0.0 \
    FLASK_RUN_PORT=5000 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app
CMD ["flask", "run"]
