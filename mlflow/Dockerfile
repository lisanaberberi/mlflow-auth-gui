ARG MLFLOW_VERSION=2.14.3
FROM ghcr.io/mlflow/mlflow:v${MLFLOW_VERSION}
RUN apt-get update && apt-get upgrade -y
COPY --chown=root:root ./requirements.txt /tmp/requirements.txt
RUN pip install -r /tmp/requirements.txt
COPY --chown=root:root ./srv/ /srv/
WORKDIR /srv
ENTRYPOINT [ "mlflow" ]
