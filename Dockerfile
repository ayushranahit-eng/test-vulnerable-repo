FROM python:3.11
ARG API_TOKEN=secret-build-token
ADD . /app
WORKDIR /app
RUN chmod 777 /app
CMD ["python", "app/vulnerable.py"]
