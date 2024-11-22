FROM node:20 AS builder
ARG MLFLOW_OIDC_AUTH_VERSION=2.1.0
RUN apt-get update && \
    apt-get install -y python3 python3-pip python3-build python3-venv python-is-python3 git && \
    git clone https://github.com/data-platform-hq/mlflow-oidc-auth.git /app
WORKDIR /app

# Fix when maximumError 1mb is fixed
RUN git checkout v${MLFLOW_OIDC_AUTH_VERSION} && \
    sed -i 's/"maximumError": "1mb"/"maximumError": "2mb"/' web-ui/angular.json && \
    ./scripts/release.sh ${MLFLOW_OIDC_AUTH_VERSION}

FROM python:3.12
ARG MLFLOW_VERSION=2.18.0
COPY --from=builder /app/dist/mlflow_oidc_auth-*.whl /tmp/
RUN groupadd --gid 1001 mlflow && \
    useradd --uid 1001 --gid mlflow --shell /bin/bash mlflow && \
    pip install psycopg2 boto3 && \
    # pip install mlflow==${MLFLOW_VERSION} && \
    pip install mlflow && \
    pip install /tmp/mlflow_oidc_auth-*.whl

RUN mkdir /work && chown mlflow:mlflow /work
USER mlflow
WORKDIR /work
ENTRYPOINT [ "mlflow" ]
