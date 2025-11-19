FROM python:3.9-slim

# Install system dependencies if needed
RUN apt-get update && apt-get install -y build-essential

WORKDIR /app
COPY . /app

RUN pip install --no-cache-dir -r requirements.txt

ENV FLASK_APP=flask_brevets.py
ENV FLASK_RUN_HOST=0.0.0.0

EXPOSE 5000

CMD ["python", "-u", "flask_brevets.py"]
