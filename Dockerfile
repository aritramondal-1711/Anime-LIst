FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN apt update && apt install -y
RUN apt install gcc pkg-config libmariadb-dev build-essential -y

COPY . /app

RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 8000

RUN chmod 755 StartUp.sh

CMD ["sh","StartUp.sh"]
