FROM ghcr.io/mlflow/mlflow:latest
RUN apt-get update && apt-get upgrade -y
COPY --chown=root:root ./requirements.txt /tmp/requirements.txt
RUN pip install -r /tmp/requirements.txt
COPY --chown=root:root ./srv/ /srv/
WORKDIR /srv
ENTRYPOINT [ "mlflow" ]