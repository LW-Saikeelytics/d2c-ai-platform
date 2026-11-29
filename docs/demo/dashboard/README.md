# DreamNest D2C - Power BI Dashboard Showcase

## Overview

DreamNest is a synthetic direct-to-consumer business
analytics platform.

The Power BI reporting layer transforms validated
simulation and warehouse data into interactive
business intelligence dashboards.

Three report pages were built and verified locally.

These screenshots represent a local Power BI Desktop
report, not a publicly deployed Power BI service.

---

## 1. Executive Dashboard

![DreamNest Executive Dashboard](executive_dashboard.png)

### Purpose

Provide an executive-level overview of revenue,
orders, customer conversion, and business performance.

### Headline KPIs

| Metric | Displayed value |
|---|---:|
| Total Revenue | INR 53,812,160 |
| Total Orders | 2,913 |
| Average Order Value | INR 18,473.11 |
| Decision-to-Order Rate | 5.41% |

### Visualizations

- Revenue trend matrix and heatmap
- Revenue distribution by region
- Revenue by acquisition/sales channel
- Revenue contribution by product category
- Date-range filtering

### Business use case

Business stakeholders can identify revenue
concentration, compare channels, and examine
category-level performance.

---

## 2. Product & Customer Diagnostics

![Product and Customer Diagnostics](product_customer_diagnostics.png)

### Purpose

Analyze customer purchasing behavior, segment-level
performance, product demand, and repeat buying.

### Displayed insights

- Overall buyer penetration: 14.15%
- SEG-004 buyer penetration: 43.50%
- Engaged behavior-profile penetration: 62.40%

### Visualizations

- Customer purchase patterns by product type
- Buyer penetration by customer segment
- Behavior-profile and acquisition-channel analysis
- Average unit price versus units sold
- Repeat buyers versus one-time buyers
- Segment, product and channel filters

### Business use case

Analysts can identify customer segments with strong
purchase activity and explore differences in product
demand and repeat-buying behavior.

---

## 3. Action Center

![DreamNest Action Center](action_center.png)

### Purpose

Investigate shopping engagement, cart abandonment,
and potential areas for business intervention.

### Displayed insights

| Metric | Displayed value |
|---|---:|
| Cart Abandonment Rate | 70.12% |
| Cart Abandonments | 13,963 |

### Visualizations

- Shopping engagement event-count funnel
- Cart abandonment rate gauge
- Abandonment by product type
- Cart outcomes by acquisition channel
- Geographic cart-abandonment analysis
- Product, channel and date filters

### Business use case

Teams can explore where shopping activity ends
without purchase and identify categories or
channels for further investigation.

The funnel shows event counts, not necessarily
unique customers following one sequential path.
Cart abandonment is an alternative cart outcome.

---

## Data and Interpretation Notes

- All business activity is synthetic.
- Values shown are from the captured Power BI views.
- Date ranges and slicers affect displayed metrics.
- The underlying reference simulation spans 90 days.
- The validated clean dataset contains 2,913 orders.
- These are analytical demonstrations, not actual
  commercial operating results.
- Dashboard screenshots do not reproduce the
  full interactive Power BI experience.

## Related Documentation

- [Demo dataset](../dataset/README.md)
- [Architecture diagrams](../../architecture_diagram.md)
- [Platform architecture](../../architecture.md)

## Project File

The original Power BI Desktop report is maintained
locally as DreamNest D2C Project.pbix.

The PBIX file is not included in this GitHub showcase.