# M14 D2C AI Platform — Local Scheduled Simulation Runbookq

**Phase:** 12 — Scheduled Simulation Jobs
**Scope:** Windows local scheduling (cloud scheduling is deferred to Cloud Deployment)
**Decision:** Keep the verified daily Windows scheduled task **disabled until needed**.

## 1. What is implemented

- Reusable entrypoint: `d2c-api/src/services/scheduled_simulation.py`.
- Reuses the existing `run_managed_simulation()` engine and its run workspaces, execution lock, status records, logs, and timeout/error handling.
- Default invocation is **dry run** (configuration validation only). Actual execution requires `--run` **and** explicit authorization in the process environment.
- Settings are validated via `SimulationConfig`, `SimulationStartRequest`, and `load_environment_settings()`.
- The fixed generator seed is `42`; supported scenarios are checked against the existing scenario registry.
- Managed workload caps: days 1–30, customers 1–1,000, and days × customers ≤ 7,000.
- The default development config currently specifies `baseline`, 7 days, 100 customers, seed `42`.

## 2. Safety and current state

**Windows task name:** `M14-D2C-Simulation-Daily`
**Daily trigger:** 09:00 local Windows time (configured placeholder)
**State:** **Disabled** (deliberately)
**Executable:** `<project-root>/.venv/Scripts/python.exe`
**Working directory:** `<project-root>/d2c-api`
**Arguments:** `-m src.services.scheduled_simulation` (no `--run`)
**Overlapping instances:** `IgnoreNew`
**Logon type:** Interactive (requires an available signed-in session)
**Battery restriction at verification:** `DisallowStartIfOnBatteries = True`

The trigger can be enabled while the **task itself** is disabled. A disabled task **does not automatically run**. We are deliberately not enabling the daily recurring task.

**Do not change the task arguments to include `--run` or enable recurring execution without an explicit operational decision.** Avoid uncontrolled accumulation of generated data. The production environment prohibits scheduler execution under the current security model; do not bypass that restriction.

## 3. Run a dry-run validation manually

From **VS Code PowerShell** in the repository root:

```powershell
Push-Location ".\d2c-api"
python -m src.services.scheduled_simulation
$exitCode = $LASTEXITCODE
Pop-Location
Write-Host "Scheduler dry-run exit code: $exitCode"
```

Expected: `Mode: DRY RUN`, `Simulation executed: NO`, `SCHEDULED SIMULATION DRY RUN PASSED.`, exit code `0`.

## 4. Inspect the Windows scheduled task without running it

```powershell
$task = Get-ScheduledTask -TaskName "M14-D2C-Simulation-Daily"
$task | Format-List TaskName, State
$task.Actions | Format-List Execute, Arguments, WorkingDirectory
$task.Triggers | Format-List Enabled, StartBoundary
$task.Settings | Format-List Enabled, MultipleInstances, DisallowStartIfOnBatteries
Get-ScheduledTaskInfo -TaskName "M14-D2C-Simulation-Daily" |
    Format-List LastRunTime, LastTaskResult
```

Expected current state: `Disabled`, with scheduler arguments **without** `--run`. `LastTaskResult = 0` indicates the most recent execution completed successfully; it does not itself prove a recurring trigger is enabled.

## 5. Recreate a safe, disabled dry-run task on another Windows machine

After cloning the repo and installing dependencies in `<project-root>/.venv`, run in **PowerShell** from the repo root. This only registers a **disabled** task. Task Scheduler registrations are Windows-local and are **not** stored in Git.

```powershell
$taskName = "M14-D2C-Simulation-Daily"
$projectRoot = (Get-Location).Path
$pythonExe = Join-Path $projectRoot ".venv\Scripts\python.exe"
$apiRoot = Join-Path $projectRoot "d2c-api"

if (-not (Test-Path $pythonExe)) { throw "M14 virtual environment Python not found" }
if (Get-ScheduledTask -TaskName $taskName -ErrorAction SilentlyContinue) {
    throw "Task already exists; inspect it rather than replacing it"
}

$action = New-ScheduledTaskAction `
    -Execute $pythonExe `
    -Argument "-m src.services.scheduled_simulation" `
    -WorkingDirectory $apiRoot
$trigger = New-ScheduledTaskTrigger -Daily -At "09:00"
$settings = New-ScheduledTaskSettingsSet -Disable -MultipleInstances IgnoreNew
$principal = New-ScheduledTaskPrincipal `
    -UserId ([System.Security.Principal.WindowsIdentity]::GetCurrent().Name) `
    -LogonType Interactive `
    -RunLevel Limited
Register-ScheduledTask -TaskName $taskName -Action $action `
    -Trigger $trigger -Settings $settings -Principal $principal `
    -Description "M14 D2C scheduler — disabled dry-run by default" -ErrorAction Stop
```

## 6. Results already verified (29 November 2026)

| Check | Observed result |
|---|---|
| Python scheduler dry run | Passed; no simulation executed |
| Disabled execution safety gate | Rejected `--run` with exit code `2` |
| Authorized one-off development execution | `COMPLETED`, exit code `0` |
| New managed run | `api_run_7d5e79a1f17d41408fe6fe7f3ead81f4` |
| Windows Task Scheduler manual dry run | `LastTaskResult = 0` |
| Temporary one-time automatic trigger | Fired 29 Nov 2026, 15:54:03 IST; `LastTaskResult = 0` |
| Temporary task | Removed after validation |
| Permanent daily task | Remains **Disabled** |
| Scheduler source | Committed and pushed as `4b4477c` |

The frozen 90-day reference simulation is separate and was not overwritten by these scheduler checks.

## 7. Future activation and cloud handoff

- **Current decision:** Do not activate daily execution. No more recurring task tests are required for local closure.
- If daily execution is later desired, agree on frequency, time zone, retention, machine uptime, and execution mode first. Verify process-level `M14_ENV=development` and `M14_ENABLE_SIMULATION_START=1` only for approved development runs. An interactive shell's environment is **not automatically inherited** by Windows scheduled tasks; a dedicated controlled launcher or equivalent configuration is required for actual scheduled runs.
- Before enabling unattended execution, add persistent task stdout/stderr capture and a clear run-retention policy. The current dry-run task's exit code is visible through Task Scheduler.
- During the later Google Cloud stage, adapt this pattern to an authenticated scheduled cloud job and cloud-native logging/storage. Do not enable unauthenticated simulation execution in production.

## 8. Deliverable acceptance

**Local scheduling implementation:** Complete and verified.
**Recurring task:** Intentionally disabled by project decision.
**GitHub documentation:** Save and commit this runbook to `docs/operations/scheduled_simulation.md`.
**Cloud scheduling:** Deferred to the cloud deployment deliverable.