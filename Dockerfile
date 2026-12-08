FROM python:3.14.10-slim
FROM python:3.14-slim

WORKDIR /app

COPY . /app
COPY . .

RUN pip install --no-cache-dir -r requirements.txt
RUN pip install -r requirements.txt

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "main:app"]
CMD ["gunicorn", "main:app", "--bind", "0.0.0.0:5000"]
