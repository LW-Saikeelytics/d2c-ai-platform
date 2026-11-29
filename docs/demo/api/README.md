# DreamNest D2C - Sample API Calls

## Overview

DreamNest exposes a FastAPI interface for
simulation management, scenario discovery,
run history, dataset access, and validation.

The examples below use the locally configured
API base URL:

`http://127.0.0.1:8003`

The API must already be running before executing
these requests. The host and port may vary by
environment.

The commands in the examples below use GET
requests and do not start simulations.

## 1. Health Check

**Endpoint:** `GET /health`

### PowerShell

```powershell
$base = "http://127.0.0.1:8003"
Invoke-RestMethod "$base/health" |
    ConvertTo-Json -Depth 5
```

### cURL

```powershell
curl.exe -sS "http://127.0.0.1:8003/health"
```

### Verified response

```json
{
  "service": "m14-d2c-api",
  "status": "healthy",
  "version": "0.1.0"
}
```

## 2. List Available Scenarios

**Endpoint:** `GET /api/v1/scenarios`

### PowerShell

```powershell
Invoke-RestMethod "$base/api/v1/scenarios" |
    ConvertTo-Json -Depth 10
```

### cURL

```powershell
curl.exe -sS "http://127.0.0.1:8003/api/v1/scenarios"
```

The response contains:

- `total`: Number of registered scenarios
- `scenarios`: Array of scenario definitions

Each scenario object contains:

- `name`
- `description`
- `override_sections`

The actual scenario values come from the
configured scenario registry.

## 3. List Simulation Runs

**Endpoint:** `GET /api/v1/runs`

### PowerShell

```powershell
$runs = Invoke-RestMethod "$base/api/v1/runs"
$runs | ConvertTo-Json -Depth 10
```

### cURL

```powershell
curl.exe -sS "http://127.0.0.1:8003/api/v1/runs"
```

The response contains `total` and `runs`.

Each public run includes these fields:

- `run_id`
- `status`
- `scenario`
- `days`
- `customers`
- `created_at`
- `started_at`
- `finished_at`
- `exit_code`

The number of runs and their values depend
on locally stored simulation history.

## 4. Get an Existing Run

**Endpoint:** `GET /api/v1/runs/{run_id}`

The following example selects a run ID from
the API instead of inventing one.

### PowerShell

```powershell
$runs = Invoke-RestMethod "$base/api/v1/runs"

if ($runs.total -gt 0) {
    $runId = [uri]::EscapeDataString(
        [string]$runs.runs[0].run_id
    )

    Invoke-RestMethod "$base/api/v1/runs/$runId" |
        ConvertTo-Json -Depth 10
} else {
    Write-Host "No simulation runs available."
}
```

### Error behavior

- HTTP 422: Invalid simulation run ID
- HTTP 404: Simulation run not found

The endpoint returns the same nine
public run fields listed above.

## 5. Filter and Paginate Run History

**Endpoint:** `GET /api/v1/run-history`

### PowerShell

```powershell
$url = "$base/api/v1/run-history?page=1&page_size=5&sort_by=started_at&order=desc"

Invoke-RestMethod $url |
    ConvertTo-Json -Depth 12
```

### cURL

```powershell
curl.exe -sS "http://127.0.0.1:8003/api/v1/run-history?page=1&page_size=5&sort_by=started_at&order=desc"
```

### Query parameters

| Parameter | Default | Description |
|---|---|---|
| status | None | Optional execution-status filter |
| scenario | None | Optional supported scenario |
| sort_by | started_at | Sort field |
| order | desc | asc or desc |
| page | 1 | Positive page number |
| page_size | 20 | Records per page, 1-100 |

Supported sort fields:

- `run_id`
- `created_at`
- `started_at`
- `finished_at`
- `duration_seconds`

### Verified response structure

- `total_runs`: Total runs before filtering
- `filtered_total`: Runs matching filters
- `status_counts`: Execution status totals
- `scenario_counts`: Scenario totals
- `filters`: Applied status and scenario filters
- `sort`: Applied field and direction
- `pagination`: Page metadata
- `runs`: Records on the requested page

Pagination includes:

- `page`
- `page_size`
- `total_pages`
- `has_previous`
- `has_next`

Missing timestamp or duration sort values
are placed last.

The run ID is used as a deterministic
tie-breaker.

### Error behavior

Invalid query parameters can return HTTP 422.

Certain unavailable-history conditions
return HTTP 500.

## 6. Additional Implemented Endpoints

The following routes were identified in
the FastAPI source but are not executed
by the read-only examples above.

| Method | Endpoint |
|---|---|
| GET | `/api/v1/scenarios/{scenario_name}` |
| GET | `/api/v1/runs/{run_id}/datasets` |
| GET | `/api/v1/runs/{run_id}/datasets/{dataset_id}` |
| GET | `/api/v1/runs/{run_id}/metrics` |
| GET | `/api/v1/runs/{run_id}/validations` |
| GET | `/run-history` |
| POST | `/api/v1/config/validate` |
| POST | `/api/v1/runs` |

`POST /api/v1/runs` starts a simulation.

It is intentionally excluded from the
copy-and-run examples to prevent accidental
simulation execution.

The dataset-download endpoint should be
used only when the requested file is intended
for local use or sharing.

## Safety and Reproducibility

- All DreamNest business data is synthetic.
- GET examples do not create simulation runs.
- Live responses depend on locally stored data.
- No access tokens or private paths are included.
- Simulation execution requires a separate
  explicitly configured request.
- Example requests use the locally configured
  FastAPI service, not a public cloud deployment.
- These response contracts were inspected in
  source code; live runtime testing is a
  separate validation step.

## Related Documentation

- [Demo dataset](../dataset/README.md)
- [Power BI dashboards](../dashboard/README.md)
- [Architecture diagrams](../../architecture_diagram.md)