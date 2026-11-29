# DreamNest | M14 D2C AI Platform

**Synthetic commerce simulation · Data engineering · Machine learning · Business intelligence · API services**

DreamNest is a portfolio-scale, Python-based **direct-to-consumer (D2C) analytics platform** designed to simulate ecommerce behavior, validate synthetic business data, engineer analytics-ready datasets, develop baseline ML intelligence, and serve operational capabilities through an API.

The platform connects four engineering components—**simulation, data pipelines, ML, and API services**—with a PostgreSQL analytics warehouse and Power BI reporting. The goal is to demonstrate how business activity can move through an end-to-end, testable data and analytics workflow, rather than presenting isolated notebooks or dashboards.

> **Project status:** Local Dockerized services, continuous integration, scheduled-job verification, persistent-storage backup/restore testing, and monitoring checks are complete. Cloud deployment and cloud-dependent continuous delivery remain planned. The historical dataset and evaluation artifacts are preserved as reference evidence; not all components are deployed to production.

## At a glance

| Area | Verified project evidence |
|---|---|
| Reference simulation | 90 days; 10,000 customers |
| Synthetic activity | 2,915 raw orders; 96,632 raw events |
| Validated analytics | 2,913 clean orders; 96,508 clean events |
| Reconciled revenue | **₹53,812,160** (synthetic warehouse revenue) |
| ML baselines | Five experiments across classification, regression, clustering, and recommendation |
| Business intelligence | Three Power BI dashboards; screenshots and documentation published |
| Automation and quality | GitHub Actions CI, Docker health checks, structured logging, ETL audit, and local scheduling verification |

*These are synthetic results for platform demonstration, not actual commercial performance.*

## Business problem

D2C teams need consistent customer, order, event, and product data to answer questions about revenue, customer behavior, conversion, retention, and campaign performance. Real production datasets can be inaccessible or sensitive, while disconnected synthetic samples often lack believable relationships and measurable quality.

DreamNest addresses this by bringing together:

1. **A behavior-aware simulation** of customers, events, conversions, and orders over multiple days.
2. **Validated data processing** from raw records into analytical and warehouse-ready tables.
3. **Baseline ML experiments** for predictive and descriptive customer intelligence.
4. **Business-facing reporting** in Power BI and service access through FastAPI.
5. **Engineering controls** for reproducibility, observability, testing, and local operations.

## Platform architecture

```text
Synthetic customer / product master data and scenario configuration
                           |
                           v
              D2C simulation engine
       (behavior, events, conversion, orders)
                           |
                           v
                    Raw datasets
                           |
                           v
          Validation and ETL/ELT pipelines
                           |
                +----------+-----------+
                |                      |
                v                      v
       Processed / Parquet       PostgreSQL warehouse
       analytics datasets        facts + dimensions
                |                      |
                +----------+-----------+
                           |
                +----------+-----------+
                |          |           |
                v          v           v
             ML models   FastAPI    Power BI

Local platform operations: Docker Compose, CI checks, structured logs,
persistent volumes, backup/restore validation, and scheduled-job controls.
```

This is a **logical data-flow diagram**, not a claim that every component runs continuously inside one production deployment. See [platform architecture](docs/architecture.md) for the existing layer-by-layer description. See the [published architecture diagrams](docs/architecture_diagram.md).

## Repository modules

| Directory | Responsibility |
|---|---|
| [`d2c-synthetic-data/`](d2c-synthetic-data/) | Customer, event, behavior, conversion, order, and multi-day simulation logic |
| [`d2c-data-platform/`](d2c-data-platform/) | Data validation, ETL/ELT, Parquet analytics layers, dimensional modeling, and warehouse workflows |
| [`d2c-ml-intelligence/`](d2c-ml-intelligence/) | ML baselines, experiment tracking, and model evaluation |
| [`d2c-api/`](d2c-api/) | FastAPI application, simulation management, configuration, and observability |
| [`docs/`](docs/) | Architecture, developer instructions, operational runbooks, and curated demo evidence |
| [`.github/workflows/ci.yml`](.github/workflows/ci.yml) | Continuous-integration workflow |
| [`compose.yaml`](compose.yaml) | Local Docker Compose service definitions and persistent volumes |

## Synthetic data generation and validation

The frozen reference run, `simulation_run_20261004_120957`, is the basis for the following reconciled figures:

| Metric | Recorded value |
|---|---:|
| Simulation days | 90 |
| Customers | 10,000 |
| Raw orders | 2,915 |
| Raw events | 96,632 |
| Clean orders | 2,913 |
| Clean events | 96,508 |
| Reconciled warehouse revenue | ₹53,812,160.00 |

Two orders associated with product `PRD-MAT-006` were excluded because they occurred before its launch on simulation day 6. A further 124 raw events were excluded from the processed event dataset; those differences are recorded in the raw-to-clean reconciliation.

The platform preserves historical source artifacts and validates cross-table relationships rather than treating all generated rows as automatically valid. See the [architecture document](docs/architecture.md) and [data platform README](d2c-data-platform/README.md) for the engineering layers.

## Data engineering and warehouse

The data platform organizes data into **raw, processed, and analytics/Parquet layers**, then supports SQL warehouse modeling for business analysis. The analytical model includes customer and product dimensions alongside order, event, and daily-metric facts.

Quality checks and reconciliation are part of the workflow. In the verified local Docker pipeline run, the ETL validation completed with a **10/10 audit result**. The frozen data-platform output fingerprint was also verified during earlier engineering checks.

Operational execution logs contain UTC timestamps, execution IDs, stage names, statuses, durations, and error-type metadata. The existing Docker-backed ETL log audit confirmed an `integrity_audit` success and overall `pipeline_execution` success. See [monitoring operations](docs/operations/monitoring.md).

## Machine learning intelligence

Five baseline experiments are preserved as portable portfolio evidence:

| Baseline | ML approach | Intended analytical question |
|---|---|---|
| Churn prediction | Logistic regression classification | Which customers may stop engaging? |
| Purchase propensity | Logistic regression classification | Which customers are more likely to purchase? |
| Customer lifetime value (CLV) | Random forest regression | How might customer value vary? |
| Customer segmentation | K-means clustering | Which behavioral groups appear in the data? |
| Product recommendations | Global popularity baseline | Which products are broadly relevant based on observed popularity? |

The experiment registry records model identifiers, parameters, dataset snapshots, and metrics. Consult the actual experiment files for measured outcomes; **no model performance claims are implied by the choice of algorithms**.

- [CSV experiment snapshot](docs/demo/ml/experiment_log.csv)
- [JSONL experiment snapshot](docs/demo/ml/experiment_log.jsonl)

These snapshots are preserved separately from mutable local experiment logs.

## Business intelligence

Three Power BI dashboards have been built as part of the BI layer. The reporting work uses the cleaned analytics and warehouse metrics to explore business performance and customer behavior. The `.pbix` workspace file is currently retained locally and is **not yet published in this repository**; screenshots and portfolio-facing documentation are published in the [Power BI dashboard showcase](docs/demo/dashboard/README.md).

This distinction keeps the public README accurate without suggesting that a downloadable dashboard or public Power BI service is already available.

## FastAPI and service health

The API provides the service layer for platform operations. The health endpoint has been verified locally in the Dockerized environment.

**Local health check** (when the API service is running):

```powershell
Invoke-RestMethod http://127.0.0.1:8003/health
```

Observed response from the verified local API:

```json
{
  "service": "m14-d2c-api",
  "status": "healthy",
  "version": "0.1.0"
}
```

The Docker container health status was also verified as `healthy`. Five read-only API routes were tested against the running local service. See [sample API calls](docs/demo/api/README.md) for PowerShell and cURL examples, response contracts, and limitations.

## Local production-engineering evidence

| Capability | Verified local state | Limitations / follow-up |
|---|---|---|
| Dockerization | Multi-service Compose configuration, API health check, and batch pipeline runs verified | Cloud hosting pending |
| Continuous integration | GitHub Actions run with **5/5 jobs passed** | Cloud continuous delivery pending |
| Scheduled simulation | Windows Task Scheduler configuration, manual invocation, and one-time automatic trigger verified | Recurring task deliberately left **disabled**; cloud scheduling pending |
| Persistent storage | Five Docker volumes; backup archives created | Cloud persistence pending |
| Restore integrity | ETL/output volume restored into an isolated temporary volume; **411/411 SHA-256 files matched** | Remaining backup archives were created but not each restore-tested |
| Monitoring | Structured JSONL logger and job-boundary tests passed; API health and ETL logs verified | Centralized cloud monitoring and alerting pending |
| Repository hygiene | Runtime ML logs ignored; curated demo snapshots preserved; tracked-file hygiene audit passed | Final portfolio/security review remains appropriate |

Operational documentation:

- [Scheduled simulation operations](docs/operations/scheduled_simulation.md)
- [Persistent storage and recovery](docs/operations/persistent_storage.md)
- [Monitoring and observability](docs/operations/monitoring.md)
- [Production logging design](d2c-api/docs/production_logging.md)

### Historical performance reference

One historical simulation of 90 days and 10,000 customers recorded:

- Simulation execution time: **43.4279 seconds**
- Peak Python-tracked memory: **56.54 MB**
- Calculated throughput: approximately **20,724 customer-days/second**

This is a **single historical simulation benchmark**, not an end-to-end ingestion benchmark, production service-level objective, or concurrent load test.

## Setup and safe verification

**Prerequisites:** Python environments required by each module, Docker/Compose for local containers, and database configuration where applicable. Module dependency lists and environment-specific setup instructions live in the repository documentation; exact fresh-machine compatibility has not yet been independently verified.

Start with the [developer guide](docs/developer_guide.md) and the component-specific `requirements.txt` files. For a safe inspection of an existing local stack:

```powershell
docker compose ps
```

If the API is already running, use the `/health` request shown above. Avoid starting simulations, retraining models, or rebuilding warehouse data against the frozen reference artifacts without deliberate isolation and configuration review.

### Example simulation configurations

- [`development_simulation.json`](d2c-api/config/development_simulation.json)
- [`festive_peak_demo.json`](d2c-api/config/examples/festive_peak_demo.json)
- [`low_inventory_demo.json`](d2c-api/config/examples/low_inventory_demo.json)
- Additional master data and scenarios in [`d2c-synthetic-data/config/`](d2c-synthetic-data/config/)

See [API configuration documentation](d2c-api/config/README.md).

## Validation and reproducibility

Previous checks confirmed:

- Deterministic seed configuration and source-hash verification.
- Frozen data-platform output-fingerprint verification.
- **28/28 discovered API regression modules** passed in the recorded verification run.
- Reconciliation of warehouse staging, facts, and daily business metrics.
- Preservation of historical datasets during local production-engineering checks.

These are recorded validation outcomes, not a guarantee that every fresh environment or future commit will pass without setup. For repeatable verification, consult the [developer guide](docs/developer_guide.md) and the documented component test entrypoints.

## Project status and upcoming work

**Completed locally:** Dockerization, GitHub Actions continuous integration, local scheduled-job verification, Docker volume backup and isolated restore test, health/logging observability checks, repository hygiene review, and three Power BI dashboards built locally.

**Portfolio evidence published:** Architecture diagrams, demo dataset, Power BI dashboard screenshots and documentation, and validated sample API calls. **Remaining portfolio preparation:** Resume-ready project bullets and interview explanation.

**Deferred until the end:** Cloud deployment, cloud-dependent CD/scheduling/storage/monitoring, followed by the final end-to-end production test. The local scheduler is intentionally disabled to avoid unwanted recurring runs.

## Additional documentation

- [Power BI dashboard showcase](docs/demo/dashboard/README.md)
- [Sample API calls](docs/demo/api/README.md)

- [Demo dataset](docs/demo/dataset/README.md)

- [Architecture diagrams](docs/architecture_diagram.md)

- [Platform architecture](docs/architecture.md)
- [Developer guide](docs/developer_guide.md)
- [Data platform README](d2c-data-platform/README.md)
- [API configuration README](d2c-api/config/README.md)
- [ML experiment snapshots](docs/demo/ml/)

---

**Project note:** DreamNest is an engineering and analytics portfolio demonstration. Data, revenue, and model-evaluation examples are synthetic or recorded from controlled local tests. Public cloud deployment and comprehensive end-to-end production acceptance are not yet claimed.
