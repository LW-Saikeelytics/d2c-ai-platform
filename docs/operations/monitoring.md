# M14 — Local Monitoring & Observability Operations Runbook

**Project:** DreamNest D2C AI Platform (M14)
**Phase:** 12 — Monitoring & Observability
**Scope:** Verified local Docker/API, Python logger, job-boundary tests, and Data Engineering pipeline logging. Cloud monitoring is deferred until deployment.
**Evidence date:** November 29, 2026

## 1. Monitoring inventory

| Layer | Implementation | What is verified |
|---|---|---|
| Docker API health | Docker Compose `api` service and `/health` endpoint on local port `8003` | API health returned `status: healthy`; Docker container status `healthy` |
| HTTP request logs | `docker compose logs api` | Repeated `GET /health` requests returned HTTP 200 |
| Structured production events | `d2c-api/src/observability/production_logger.py` | Isolated JSONL formatting; INFO/WARNING/ERROR; UTC timestamps; execution IDs and error types; unsafe event IDs rejected; exception messages excluded |
| Job lifecycle boundary | `d2c-api/src/observability/job_boundary.py` | Mocked job start/success/failure paths and rejection of direct live execution without a supplied runner |
| ETL pipeline execution logs | Docker volume `m14-data-logs`, file `/pipeline_runs.jsonl` | Structured, persisted stage statuses, execution IDs, UTC timestamps, durations and final status |
| Pipeline integrity report | Docker volume `m14-data-reports`, file `/parquet_integrity_report.json` | Earlier integrity audit passed for 366 Parquet files and 90 reconciled days |
| ML experiment tracking | Docker volume `m14-ml-experiments` | Existing `experiment_log.csv` and `experiment_log.jsonl` persisted; not a live alerting solution |

Do not confuse **component tests** with full production monitoring coverage. Automated alerting, aggregation, centralized dashboards and cloud service metrics are not yet configured.

## 2. Local health and log checks

Run from the repository root in VS Code PowerShell:

```powershell
cd "C:\Users\SAI KIRAN\OneDrive\Desktop\PROJECT\d2c_ai_platform"

docker compose ps

$health = Invoke-RestMethod -Uri "http://127.0.0.1:8003/health" -Method Get
$health | ConvertTo-Json

# Read recent access and container messages
docker compose logs --tail 50 api

# Inspect Docker health state
docker inspect --format '{{.State.Health.Status}}' m14-d2c-platform-api-1
```

Expected local health evidence from the verified session:

```json
{"service":"m14-d2c-api","status":"healthy","version":"0.1.0"}
```

Use the **actual current container name** from `docker compose ps` if the generated name differs. A passing `/health` indicates that the endpoint responds, not that the entire ETL/ML/storage/cloud ecosystem is healthy.

## 3. Run existing observability tests

From the project root:

```powershell
Push-Location ".\d2c-api"
python -m src.observability.production_logger_test
python -m src.observability.job_boundary_test
Pop-Location
```

Verified November 29, 2026:
- `PRODUCTION LOGGER TEST PASSED.`
- `JOB BOUNDARY TEST PASSED.`
- Mocked job boundary tests launched **zero** real subprocesses, generator executions or ML training runs.
- The formatter deliberately excludes raw exception messages and stack traces to reduce leakage of sensitive diagnostic content.

## 4. Read persistent pipeline logs safely

The ETL pipeline stores JSONL logs in `m14-data-logs`. Mount the volume read-only for inspection:

```powershell
docker run --rm `
    --mount "type=volume,source=m14-data-logs,target=/audit,readonly" `
    alpine:3.21 `
    tail -n 8 /audit/pipeline_runs.jsonl
```

Each observed JSONL record included:
- `execution_id`: correlation ID for a pipeline execution
- `source_run_id`: frozen source run identifier
- `stage`: ETL stage name or `pipeline_execution`
- `status`: e.g. `STARTED`, `REUSED`, `SUCCEEDED`
- `timestamp_utc`: offset-aware UTC timestamp
- `duration_seconds`: stage duration when available
- `error_type`: null on observed successful records

**Verified execution:** `789c14f9-1d58-4d92-bfa1-9f6e2bfd4761` for source run `simulation_run_20261004_120957`.

Last observed records from the verified session:

| Stage | Status | Duration |
|---|---|---:|
| `integrity_audit` | `SUCCEEDED` | 2.2329 seconds |
| `pipeline_execution` | `SUCCEEDED` | 2.4077 seconds |

These timings are from one execution that largely reused existing outputs, **not** a benchmark for full ETL rebuild performance.

## 5. Investigating failures

1. Inspect `docker compose ps` and `docker compose logs --tail 100 api` for container startup, crash, or HTTP errors.
2. Check `/health` and record the timestamp and observed status.
3. Inspect the latest JSONL records in `m14-data-logs` for `FAILED` or other non-success states, grouping by `execution_id`.
4. Inspect the pipeline integrity report in the separate `m14-data-reports` volume if a data-quality issue is suspected.
5. Review the relevant API run's `execution_status.json` and `execution.log` in `m14-api-runs` for simulation failures; avoid modifying files during diagnosis.
6. When reporting a problem, retain the correlation ID, component, stage, UTC timestamp, status and error type. Avoid exposing secrets or raw sensitive data.

Read-only check of the integrity report:

```powershell
docker run --rm `
    --mount "type=volume,source=m14-data-reports,target=/audit,readonly" `
    alpine:3.21 `
    cat /audit/parquet_integrity_report.json
```

**Caution:** Monitoring inspection is not a reason to enable live simulations or to rerun ETL pipelines. Use existing safety-gated commands and change-controlled processes for execution.

## 6. Operational boundaries

- Local API serves on `127.0.0.1:8003` in the tested Compose configuration. It is not publicly deployed.
- `data` and `ml` are batch Compose services; they need not appear in `docker compose ps` during idle periods.
- Scheduled daily Windows task `M14-D2C-Simulation-Daily` is deliberately **disabled**. Do not enable it for monitoring checks.
- Docker local volumes preserve data independently of container recreation but do not constitute off-host disaster recovery. See `docs/operations/persistent_storage.md` for verified volume backups and restore integrity procedures.
- Cloud logging, metrics, alert thresholds, notifications, uptime monitoring and cloud job schedules are deferred to the final cloud deployment stage.

## 7. Local monitoring acceptance evidence

As of November 29, 2026:
- API `/health` responded with `status: healthy` and version `0.1.0`.
- Docker inspected API container reported `healthy`.
- Docker logs showed repeated `GET /health HTTP/1.1` with HTTP 200.
- Both observability module tests passed.
- Read-only inspection of the ETL log volume succeeded.
- Final observed ETL record had `stage: pipeline_execution`, `status: SUCCEEDED`, `error_type: null`.

**Acceptance:** local monitoring and logging validation complete. **Not claimed:** alerts, centralized monitoring, production cloud telemetry, or verification of every live job path.
