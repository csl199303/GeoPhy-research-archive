# GeoPhy research archive

**Access:** Private  
**Review for public release:** 13 December 2027 (Asia/Shanghai)

This repository contains a limited statistical subset for *GeoPhy versus direct learning for cross-configuration prediction of solid rocket motor histories*. It supports checks of the paired run summaries and the instance counts in the second revision.

## Reproduce the reported summaries

From the repository root, run the following with Python 3.10 or newer. The script uses only the Python standard library, reads two local CSV files and prints the results.

```sh
python analysis/check_summary.py
```

| File | Contents |
| --- | --- |
| [Paired scores](data/paired_scores.csv) | Five runs of three models. Each unitless score is the equal-weight mean of the five held-out family errors. Lower is better. |
| [Instance directions](data/instance_directions.csv) | Fifteen rows, one per instance. Each column compares GeoPhy with the model named in the header. |
| [Summary script](analysis/check_summary.py) | Means, sample standard deviations, paired differences, two-sided 95% intervals, Pearson correlations and descriptive counts. |

## Reading the data

The run labels 1–5 replace the original training seed identifiers. Keep each row intact when comparing columns. Scores are rounded to six decimals so the displayed summary statistics can be checked to three significant digits. Intervals describe training variability across five paired runs on fixed cases. The calculation follows the paired contrasts in Figure 9.

For the instance counts in Table 5, `lower`, `equal` and `higher` describe GeoPhy’s error relative to each comparator **before rounding**. The rows are sorted by outcome, without names or instance identifiers. Repeated rows represent separate instances. This file supports recounting the directions, not reconstructing the underlying errors.

The expected lower / equal / higher counts are **11 / 0 / 4** against Direct-TCN and **5 / 0 / 10** against Geometry-Direct-TCN. The corresponding paired macro differences are **−0.199** and **−0.00376**. Counts indicate frequency; means also reflect the size of the differences.

## Scope and access

This is a partial deposit of aggregate results and statistical code. It excludes individual histories, geometry records, training and simulation software, model files and project correspondence. It does not support rerunning the original experiments.

The repository will remain private until at least **13 December 2027**. This is a review date, not an automatic publication date. Access remains restricted after that date unless the owner explicitly approves a public release following the project team's review. Requests for verification may be directed to the corresponding author using the manuscript contact details. Access is subject to project approval, institutional requirements and applicable software licenses.
