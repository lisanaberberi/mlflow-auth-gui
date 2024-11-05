FROM ghcr.io/mlflow/mlflow:latest
RUN apt-get update && apt-get upgrade -y
RUN pip install psycopg2-binary
COPY --chown=root:root ./srv/ /srv/
WORKDIR /srv
ENTRYPOINT [ "mlflow" ]