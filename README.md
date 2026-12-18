# GeoPhy research archive

This public repository contains two CSV files and a Python verification script for *GeoPhy Versus Direct Learning for Cross-Configuration Prediction of Solid Rocket Motor Histories*. The files let readers check the paired comparisons across five runs of three models and count how often GeoPhy had a lower, equal or higher error across 15 instances.

## Reproduce the reported summaries

Run the following command from the repository root with Python 3.10 or later. We verified the results with Python 3.12.10. The script uses only the Python standard library.

```sh
python analysis/check_summary.py
```

| File | Contents |
| --- | --- |
| [Paired scores](data/paired_scores.csv) | Five paired runs of three models. Each score is the equally weighted mean of the five held-out family errors. Lower scores indicate smaller errors. |
| [Instance directions](data/instance_directions.csv) | One row for each of 15 instances. Each column compares GeoPhy with the model named in the header. |
| [Verification script](analysis/check_summary.py) | Means, sample standard deviations, paired differences, two-sided 95% intervals, Pearson correlations and instance counts. |

## Check the results

The run labels 1–5 replace the training seed identifiers. Keep each row intact when comparing models. The scores are rounded to six decimal places. The paired intervals describe training variability across five runs on the same cases.

Subtracting each comparator’s score from GeoPhy’s score gives a mean difference of **−0.199** against Direct-TCN (Table 4) and **−0.00376** against Geometry-Direct-TCN (Table 6a).

For Table 5, `lower`, `equal` and `higher` describe GeoPhy’s error relative to each comparator before rounding. The rows are sorted by outcome and omit instance identifiers. Repeated rows represent distinct instances. The counts in that order are **11 / 0 / 4** against Direct-TCN and **5 / 0 / 10** against Geometry-Direct-TCN.

## Access to additional materials

The two CSV files and the verification script are publicly available. The authors have reserved the full processed histories and model code for follow-up research. Researchers may request specific materials for verification from the corresponding author. Access to those additional materials requires project approval and compliance with institutional requirements and software licenses.
