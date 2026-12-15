# Customer Credit Card Data Analysis

This was a class project in Power BI. I wanted to see whether customers showed different patterns in spending, balances, payments, and credit limits. The original report includes Python visuals for PCA and K-means. The workbook has not been changed.

## What I looked at

I used six numeric fields: balance, credit limit, one-off purchases, payments, purchases, and number of purchase transactions. I scaled them first so larger units would not dominate the result. Then I used PCA to reduce the number of features and K-means to compare three groups.

The repo now includes a small Python rerun that reads the `Customer_Data` table from the saved workbook. It keeps complete, distinct feature rows and does not export customer IDs or individual rows. The chart below is from that rerun, not a Power BI screenshot.

![Aggregate cluster comparison from the workbook rerun](docs/cluster_overview.png)

## What came out of the rerun

There were 4,521 usable feature rows. Four components kept 93.7% of the variance. The three clusters had 3,562, 934, and 25 rows. The group of 25 had the highest average purchases. It was also much smaller than the other two, so I would not treat it as a stable segment without checking a different sample and testing another number of clusters.

Cluster numbers are labels, not ranks or credit risk scores. These results describe the saved workbook, not a new population. They replace the rough proportions in the old report text when describing this rerun.

## Open or rerun it

- **Power BI:** Open `Customer Credit Card Data analysis project.pbix` in Power BI Desktop. The report's Python visuals need a local Python installation configured in Power BI. The original external source path isn't included; refreshing the original source is separate from reading the saved workbook.
- **Python:** From this folder, use Python 3.12. A virtual environment is recommended.

```bash
python -m pip install -r requirements.txt
python analysis/compare_segments.py "Customer Credit Card Data analysis project.pbix"
```

The script creates an aggregate CSV and chart in `outputs/`. The checked-in [summary](docs/cluster_summary.csv) and preview chart are from a verified run. No original SQL queries were bundled with the workbook, so this repo does not claim to reproduce SQL work.
