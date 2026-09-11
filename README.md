# System QA Automation Lab

A hands-on System QA / Infrastructure QA automation project inspired by real-world backend systems that manage edge devices and hardware.

## Goals

- Python + pytest test automation
- Docker-based system under test
- GitHub Actions CI/CD
- Configuration management and operational workflows
- Upgrade/downgrade and rollback testing
- Failure injection and recovery testing
- Ansible automation
- Prometheus/Grafana observability

## Phase 1

The first version contains a simulated edge device running as a Docker container and a pytest suite that validates its health, version, and configuration APIs.

## Local run

```bash
docker compose up --build -d
python -m pytest -v
```

## Architecture

```text
pytest
  |
  v
edge-device:1.0
  |
  +-- /health
  +-- /version
  +-- /config
```

More system-level scenarios will be added incrementally.