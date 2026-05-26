# Local Grafana setup for python

## Run Grafana locally

```bash
docker run --name lgtm -p 3000:3000 -p 4317:4317 -p 4318:4318 --rm -d grafana/otel-lgtm:latest
```

## Install OTEL library

```bash
uv add opentelemetry-distro opentelemetry-exporter-otlp opentelemetry-instrumentation-system-metrics
```

## Install the OTEL dependencies using opentelemetry-bootstrap to ensure compatibility

```bash
uv run opentelemetry-bootstrap -a requirements | uv pip install --requirement -
```

## Run the script

```bash
uv run opentelemetry-instrument python main.py
```
