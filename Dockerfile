FROM alpine:3.23

RUN apk add --no-cache python3

WORKDIR /app

ENV PYTHONUNBUFFERED=1

COPY app.py test_app.py ./

CMD ["python3", "app.py"]