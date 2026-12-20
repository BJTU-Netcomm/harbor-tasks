FROM python:3.11-slim@sha256:064f01707f2fc8b06bae86bb43875266c6e41bac7994e77ec5dc623c4a4d0545
RUN pip install --no-cache-dir pandas==2.2.3 numpy==2.1.3
RUN useradd --create-home agent
COPY metrics.csv k8s_states.json /app/
WORKDIR /app
RUN chown -R agent:agent /app
