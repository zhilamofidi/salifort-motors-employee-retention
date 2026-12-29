# Salifort Motors Employee Turnover & Retention Analysis

**People analytics · Python · Logistic regression · Tableau**

**Business question:** Which employee characteristics are associated with turnover at Salifort Motors, and how effectively can logistic regression identify employees who are likely to leave?

Google Advanced Data Analytics Professional Certificate capstone — fictional company case study.

[View the original Python notebook](notebooks/salifort_motors_employee_retention.ipynb) · [Explore the interactive Tableau dashboard](https://public.tableau.com/app/profile/zhila.mofidi/viz/SalifortMotorsEmployeeTurnoverRetentionAnalysis/Dashboard1)



## Interactive Tableau Dashboard

[![Salifort Motors HR Analytics Dashboard](salifort-dashboard.webp)](https://public.tableau.com/app/profile/zhila.mofidi/viz/SalifortMotorsEmployeeTurnoverRetentionAnalysis/Dashboard1)

Click the dashboard to explore the interactive visualization in Tableau Public.

## Data at a glance

| Raw records | Records after removing exact duplicates | Left | Stayed |
| ---: | ---: | ---: | ---: |
| 14,999 | 11,991 | 1,991 (16.60%) | 10,000 (83.40%) |

The original CSV contains 10 columns, including job satisfaction, number of projects, average monthly hours, performance evaluation, tenure, work accidents, promotions, department, salary and the target variable `left`. No missing values were found. The notebook removed 3,008 exact duplicate rows. Salary was also encoded as a numeric category for the model.

These are proportions in the cleaned dataset, not annual turnover rates. The data do not contain unique employee identifiers, so exact duplicate removal is a data-cleaning assumption.

## Key findings

| Employee group | Records | Employees who left | Share who left |
| --- | ---: | ---: | ---: |
| Low satisfaction (<0.4) | 2,052 | 871 | 42.45% |
| Medium satisfaction (0.4 to <0.7) | 4,528 | 590 | 13.03% |
| High satisfaction (≥0.7) | 5,411 | 530 | 9.79% |
| Low salary | 5,740 | 1,174 | 20.45% |
| High salary | 990 | 48 | 4.85% |
| Three projects | 3,520 | 38 | 1.08% |
| Seven projects | 145 | 145 | 100.00% |

Employees who stayed had a mean satisfaction score of 0.667, compared with 0.440 for those who left. Turnover was also associated with workload: all 98 records in the 300–319 monthly hours group were employees who left. These patterns suggest where HR could investigate; they do not establish which factors caused employees to leave.



## Logistic regression

The original notebook used the interquartile range (IQR) rule to exclude 824 tenure observations outside 1.5 to 5.5 years. This left 11,167 records for modeling. The model used eight predictors: satisfaction, evaluation score, number of projects, monthly hours, tenure, work accidents, promotion history and ordinal salary. Although departments were explored and dummy variables were created earlier, department was not included in the final fitted model.

The data were split into 8,375 training and 2,792 test records (75/25, stratified by turnover, random state 42).

| Test metric | Result |
| --- | ---: |
| Accuracy | 82.27% |
| Always predict stayed (baseline) | 83.13% |
| Precision for employees who left | 45.71% |
| Recall for employees who left | 27.18% |
| F1-score for employees who left | 0.341 |

| Actual outcome | Predicted stayed | Predicted left |
| --- | ---: | ---: |
| Stayed | 2,169 | 152 |
| Left | 343 | 128 |

The model identified 128 of 471 employees who left and missed 343. Its accuracy was slightly below the simple always-stay baseline. While the exploratory analysis is useful, this version of the model is not ready to guide individual retention decisions.

## HR recommendations

- Investigate workload and scheduling in teams with unusually high project counts or working hours.
- Use employee surveys and conversations to understand low job satisfaction.
- Review pay and career development opportunities while tracking retention outcomes over time.
- Before using a prediction model, test alternatives on a later sample and prioritize recall and the cost of missed employees. Review whether excluding longer-tenured employees is appropriate.

## Tools and methods

Python · pandas · NumPy · Matplotlib · Seaborn · scikit-learn · Jupyter Notebook · Tableau. Methods include descriptive statistics, exploratory visualization, correlation analysis, IQR-based outlier screening and logistic regression.

## Reproducibility and limitations

The source dataset is in [data/HR_capstone_dataset.csv](data/HR_capstone_dataset.csv). The original notebook contains saved outputs. To run it locally, adjust the CSV path to `../data/HR_capstone_dataset.csv` when running from the notebooks folder. Some exploratory cells reference training variables before the split; those cells require correction before a fresh run. The reported classification metrics come from the saved confusion matrix, not a new model run.

**December 2026 portfolio update:** The original analysis was completed as part of my Google Advanced Data Analytics capstone. AI assistance was used during the portfolio update to cross-check results, calculate evaluation metrics from existing model outputs, and improve documentation. The original notebook and analysis remain unchanged.
