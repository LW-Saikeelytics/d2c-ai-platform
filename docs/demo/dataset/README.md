# DreamNest - Demo Dataset

## Source

Frozen simulation run: `simulation_run_20261004_120957`.

The source is the validated local Data Engineering output.
The product variants come from the simulation variant master.

All customer activity is synthetic.

## Contents

| File | Scope |
|---|---|
| customers_sample.csv | Customers referenced by sampled orders |
| products_sample.csv | Complete 29-product reference catalog |
| variants_sample.csv | Complete 41-variant reference catalog |
| orders_sample.csv | 50 selected clean orders |
| events_sample.csv | Related clean customer events |
| daily_metrics_sample.csv | Full-run daily metrics for all 90 days |

## Sampling method

The 2,913 clean orders were sorted by simulation day
and order ID. Fifty evenly spaced positions were selected.

Customers were included if they appeared in those orders.

Events were included for those customers only when their
order reference was empty or pointed to one of the
selected orders.

All products and variants were retained to make catalog
relationships easy to inspect.

## Important limitations

This is a relational demo subset, not the complete dataset.

Customer lifetime metrics retain their original
full-simulation values.

Daily metrics cover the entire 90-day simulation.
They are not totals calculated from the sampled orders.

Sample order revenue must not be interpreted as total
DreamNest revenue.

The full frozen source remains unchanged.

## Validation

The extraction validates customer, product, variant,
order and event relationships before exporting files.
