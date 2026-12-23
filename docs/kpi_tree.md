# KPI tree: on-time delivery rate

## North Star
- **On-time delivery rate** = `on_time_pct` = 77.9025 % (orders delivered in 10 minutes or less, `delivery_min <= 10`)
- Owner: Regional operations director

## Influencing metrics (what operations can move)
| Metric | Formula / column | Value | How it moves the North Star | Owner |
|---|---|---|---|---|
| Evening-peak share | `evening_peak_orders / rows_clean` | 2757 / 8734 = 0.3157 | A higher share lowers the on-time rate, because more orders arrive in the evening hours when fewer riders are available per open order. | Demand and pricing manager |
| Fruits & veg share | `fruits_veg_orders / rows_clean` | 1891 / 8734 = 0.2165 | A higher share lowers the on-time rate, because this category takes longer to pick and pushes more orders past 10 minutes. | Category manager |
| Mean delivery time | `mean_delivery_min` | 8.7362 | A higher mean lowers the on-time rate, because slower orders on average mean more orders cross the 10-minute line. | Dark-store operations manager |
| Daily order volume | `rows_clean / distinct_order_dates` | 8734 / 28 = 311.9286 | Higher volume tends to lower the on-time rate, because more orders compete for the same pickers and riders. | Demand planning lead |

## Guardrails (must not get worse while pushing the North Star)
| Metric | Formula / column | Value | How pushing the North Star could damage it | Owner |
|---|---|---|---|---|
| Strict on-time rate | `on_time_pct_strict` | 65.0905 | A team aiming only at the 10-minute line can leave orders bunched at exactly 10 minutes, which count as on time but not as strictly on time. | Dark-store operations manager |
| Median delivery time | `median_delivery_min` | 9.0000 | Effort focused on orders just over the line can let the typical order get slower, even while the on-time rate rises. | Rider fleet manager |
| Blank share | `blank_delivery_min / rows_after_dedupe` | 266 / 9000 = 0.0296 | If slow deliveries go unrecorded, the on-time rate looks better while the data gets less trustworthy. | Data engineering lead |

## Descriptive, predictive or prescriptive?
This tree is descriptive, because it shows what happened over the four weeks; Part C adds estimated minutes saved per fix, which moves the analysis toward prescriptive.