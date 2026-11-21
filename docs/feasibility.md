# Feasibility spike (Step 0)

Owner: [name] · Last updated: [date] · Gate: C-07

Fill each section from a real run. Write "not tested" rather than guessing.

## C-02 — Databricks Free Edition: workspace and limits
- Workspace created: [date] · Region / cloud shown in workspace URL: [value]
- Docs page checked: https://docs.databricks.com/aws/en/getting-started/free-edition-limitations (version dated [date])

| Area | What the docs say | What I observed | Impact on this project |
|---|---|---|---|
| Compute | Serverless only; "limited compute size and usage"; quota breach shuts compute down for the day | [observed] | [impact] |
| SQL warehouse | One warehouse, 2X-Small | [observed: warehouse name, startup time] | [impact] |
| Streaming triggers | Serverless supports `availableNow` / `once` only; `processingTime` not supported | [observed: error text if processingTime tried] | [impact] |
| Outbound network | Restricted to "a limited set of trusted domains" | [observed: Open-Meteo / Nager.Date / Kafka host reachable? yes/no + error] | [impact] |
| Unity Catalog + Volumes | One metastore; Volumes recommended over DBFS | [observed: catalog name, volume created] | [impact] |
| PAT / REST API / CLI | Not stated in the limits page | [observed: token created? `databricks current-user me` works? REST call status] | [impact] |
| Jobs | Max 5 concurrent job tasks per account | [observed] | [impact] |
| Lakeflow pipelines | One active pipeline per type | [observed] | [impact] |
| Model serving | Limited number of active endpoints; no GPU | [observed: endpoint creatable? yes/no] | [impact: C-16] |
| MLflow registry (UC) | Not stated | [observed: model registered to UC? — C-05] | [impact] |

## C-03 — Kafka -> Databricks readStream
[result] · Fallback chosen: [none / local consumer -> Volume -> Auto Loader]

## C-04 — Airflow -> Databricks job
[result] · Fallback chosen: [none / split orchestration]

## C-05 — MLflow log -> register -> spark_udf
[result]

## C-06 — Open-Meteo + Nager.Date (Brazil, 2016–2018)
[result: coverage, rate limits observed]

## C-21 — GitHub Actions -> Databricks CLI auth
[result] · Fallback chosen: [none / deploy from laptop]

## Go / no-go (C-07)
[decision and one-paragraph summary]
