# Delivery Risk Control Tower

[![CI](https://github.com/VS-2K01/delivery-risk-control-tower/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/[GITHUB_USER]/delivery-risk-control-tower/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)

> **Status: under construction (M0).** Sections marked [TBD] are filled as each milestone ships.
> Every number in this README will come from a real run, linked to a notebook or MLflow run.

**Which orders in transit are likely to miss their promised delivery date, and which sellers
and routes drive lateness?** This project answers that for an e-commerce marketplace: order
lifecycle events stream through Kafka into a Databricks medallion Delta Lake, a late-delivery
classifier scores each order at carrier handoff, and an ops dashboard shows the at-risk list.

## Architecture
[TBD: docs/architecture.png (T-08)]

## Dashboard
[TBD: screenshot / GIF (T-24, T-40)]

## Results
[TBD: measured metrics only (C-19)]

## How to run
Prerequisites: Python 3.12, [uv](https://docs.astral.sh/uv/), git.

```bash
git clone https://github.com/[GITHUB_USER]/delivery-risk-control-tower.git
cd delivery-risk-control-tower
uv sync --all-groups                 # creates .venv from uv.lock
cp .env.example .env                 # fill in values locally; .env is git-ignored
uv run pre-commit install            # installs pre-commit and commit-msg hooks
uv run pytest                        # unit tests
```

Data: download the Olist dataset from Kaggle (see [docs/data_license.md](docs/data_license.md)).
The data is not stored in this repo.

[TBD: Databricks bundle deploy, Kafka, Airflow steps]

## Repo layout
```
.github/            CI workflow, Dependabot, PR template
airflow/dags/       Airflow DAGs (M4)
producer/           Kafka event replayer + Dockerfile (M3)
src/delivery_risk/  importable, unit-tested transform/feature/config code
databricks/         notebooks that call src/ (bronze, silver, gold, streaming, ml)
contracts/          versioned table schemas (data contracts)
sql/                gold views, KPI queries
tests/              unit/, integration/, dags/, data_quality/
docs/               feasibility, architecture, model card, engineering practices
```

## Design decisions and trade-offs
[TBD]

## Engineering practices
See [docs/engineering_practices.md](docs/engineering_practices.md) and [docs/secrets.md](docs/secrets.md).

## Data and license
Code: MIT ([LICENSE](LICENSE)). Data: Olist dataset, CC BY-NC-SA 4.0, not redistributed here.
Streaming events are replayed from historical orders; injected duplicates and late events are simulated.
