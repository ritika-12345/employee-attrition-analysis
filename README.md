# Employee Attrition Analysis

Predicting employee attrition using IBM HR Analytics data, with a focus on 
identifying actionable risk factors for retention strategy.

## Objective
Build a model to flag employees at risk of leaving, prioritizing **recall** — 
catching as many actual leavers as possible — while surfacing the strongest 
drivers of attrition for HR decision-making.

## Dataset
[IBM HR Analytics Employee Attrition & Performance](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset) 
(Kaggle) — 1,470 employees, 35 features including job role, income, overtime, 
tenure, and satisfaction scores.

## Key Findings
- Overall attrition rate: **16.1%**
- Employees working overtime attrite **3x more** than those who don't (31% vs 10%)
- Poor work-life balance shows the highest attrition (31%) of any rating group
- Employees who leave earn **~30% less** on average
- Entry-level employees (Job Level 1) attrite at **26%**, vs. 5% at Job Level 4

## Approach
1. Exploratory Data Analysis — attrition patterns by overtime, income, job level, work-life balance
2. Preprocessing — label + ordinal + one-hot encoding (BusinessTravel treated as ordinal)
3. Modeling — Logistic Regression, Random Forest, XGBoost, with and without class balancing
4. Evaluation — Accuracy, Recall, Precision, ROC-AUC (recall prioritized)
5. HR Dashboard — KPI cards and risk-factor visualization (Streamlit)

## Results

| Model | Recall | ROC-AUC |
|---|---|---|
| Logistic Regression (Balanced) | **66.0%** | **0.804** |
| XGBoost (Balanced) | 27.7% | 0.767 |
| Random Forest (Balanced) | 6.4% | 0.787 |

**Final model: Logistic Regression with class balancing** — best recall, 
correctly flagging 31 of 47 at-risk employees in the test set.

**Notable insight**: unlike a larger churn dataset, class balancing barely 
helped tree-based models here — likely due to the smaller sample size (1,470 
rows) limiting how well ensemble methods learn the minority-class pattern.

## HR Recommendations
- Monitor and manage overtime load — the single strongest attrition driver
- Support frequent-travel roles with adjusted compensation or scheduling
- Prioritize engagement and pay review for entry-level employees

## Tools
Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn, XGBoost, Streamlit, Jupyter Notebook

## Files
- `attrition_analysis.ipynb` — full analysis notebook
- `streamlit_dashboard.py` — interactive HR KPI dashboard
- `data/` — dataset (IBM HR Analytics CSV)