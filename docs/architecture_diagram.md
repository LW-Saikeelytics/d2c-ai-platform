# DreamNest M14 — Platform Architecture

> **Scope:** Verified local implementation and logical data dependencies. These diagrams do **not** imply that all services run continuously, that every API endpoint queries the warehouse, or that the platform has been deployed to the cloud.

## 1. Logical end-to-end data architecture

```mermaid
flowchart LR
    Master["Business master data<br/>and scenarios"]
    Sim["Synthetic simulation<br/>customers · behavior · events · orders"]
    Frozen["Frozen simulation exports<br/>90 days · 10,000 customers"]

    subgraph Engineering["Data Engineering — d2c-data-platform"]
        Raw["Raw layer"]
        Processed["Processed / validated layer"]
        Analytics["Analytics datasets<br/>and Parquet"]
        Staging["PostgreSQL staging"]
        Warehouse["PostgreSQL dimensional warehouse<br/>customers · products · days<br/>orders · events · daily metrics"]
        Raw --> Processed --> Analytics --> Staging --> Warehouse
    end

    ML["ML intelligence<br/>churn · propensity · CLV<br/>segmentation · recommendations"]
    API["FastAPI services<br/>simulation runs · metrics · datasets"]
    BI["Power BI dashboards<br/>3 built locally"]

    Master --> Sim --> Frozen
    Frozen --> Raw
    Frozen --> ML
    Frozen --> API
    Warehouse --> BI
```

**Data-flow notes**

- The frozen reference is `simulation_run_20261004_120957`: 2,915 raw orders and 96,632 raw events; 2,913 clean orders and 96,508 clean events; reconciled warehouse revenue of 53,812,160 INR.
- The ML and API branches above originate from existing simulation outputs. **No warehouse-to-API or ML-to-API integration is asserted** by this diagram.
- PostgreSQL staging and the dimensional warehouse are documented components of the data platform. PostgreSQL is **not** a service in the currently verified root `compose.yaml`.
- The Power BI `.pbix` workspace is currently held locally, rather than published as a downloadable dashboard in GitHub.

## 2. Verified local operations / deployment boundary

```mermaid
flowchart TB
    Repo["GitHub repository"]
    CI["GitHub Actions CI<br/>5 of 5 jobs passed"]
    Compose["Local Docker Compose"]
    API["api — long-running<br/>localhost:8003 · /health"]
    Data["data — batch profile<br/>ETL and integrity audit"]
    ML["ml — batch profile<br/>baseline experiments"]

    VRuns[("m14-api-runs")]
    VOutput[("m14-data-output")]
    VLogs[("m14-data-logs")]
    VReports[("m14-data-reports")]
    VML[("m14-ml-experiments")]

    Frozen["Frozen simulation files<br/>read-only bind mount"]
    Product["Product master<br/>read-only bind mount"]
    Checks["Health checks<br/>structured logs<br/>pipeline execution records"]
    Scheduler["Windows Task Scheduler<br/>configured, intentionally disabled"]
    Wrapper["Local scheduled simulation<br/>controller / safety gates"]

    Repo --> CI
    Repo --> Compose
    Compose --> API
    Compose -->|on-demand batch| Data
    Compose -->|on-demand batch| ML
    API --> VRuns
    Data --> VOutput
    Data --> VLogs
    Data --> VReports
    ML --> VML
    Frozen --> Data
    Frozen --> ML
    Product --> Data
    Product --> ML
    API -.-> Checks
    Data -.-> Checks
    Scheduler -.-> Wrapper
```

**Operational boundaries**

- The API has a local Docker health check and was verified healthy. The data and ML containers are invoked as batch jobs using the Compose `batch` profile.
- The five named Docker volumes are externally defined and were checked during local persistence and backup/restore verification.
- The Windows scheduled task was tested, but it is deliberately **disabled** to prevent unwanted automatic runs.
- GitHub Actions provides verified **CI**, not cloud continuous deployment. Cloud hosting, centralized monitoring, cloud scheduling and CD are **pending**.
- These diagrams show functional dependencies and local operational components, not automatic end-to-end orchestration or full production acceptance.

See also: [Existing architecture documentation](architecture.md), [Developer guide](developer_guide.md), [Monitoring runbook](operations/monitoring.md), [Persistent storage runbook](operations/persistent_storage.md), and [Scheduled simulation runbook](operations/scheduled_simulation.md).
