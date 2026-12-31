# Student Performance Data Visualization Dashboard

## Project overview
An interactive Streamlit dashboard for exploring student exam performance. It includes the 10 chart types requested in the assignment and shared filters that update all charts together.

## Dataset
This repository includes a **synthetic demo CSV** so the app can run immediately. Before final academic submission, replace `data/StudentsPerformance.csv` with the original public Students Performance in Exams CSV (1,000 rows, 8 original columns) and keep the same filename.

Public dataset source (original dataset):
- Kaggle: https://www.kaggle.com/datasets/spscientist/students-performance-in-exams
- Public CSV mirror used for reference: https://github.com/CodeVinayak/Student-Performance-Analysis-Machine-Learning/blob/main/StudentsPerformance.csv

The public source has 1,000 student records and these original columns: gender, race/ethnicity, parental education, lunch, test preparation, math score, reading score, writing score. The app derives total_score, average_score, performance_band and student_id.

## Folder structure
```text
student_performance_dashboard/
├── data/
│   └── StudentsPerformance.csv
├── notebooks/
│   └── analysis.ipynb
├── app.py
├── charts.py
├── filters.py
├── requirements.txt
└── README.md
```

## Setup (Windows PowerShell)
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py -m streamlit run app.py
```
If `py` is not recognized, install Python 3 from https://www.python.org/downloads/ and tick **Add Python to PATH** during setup. Restart VS Code after installation.

## Charts
1. Pie chart — performance band proportions
2. Histogram — average score distribution
3. Line chart — subject averages by parental education
4. Bar chart — average score by gender
5. Scatter plot — math vs reading
6. Box plot — subject score spread and outliers
7. Heatmap — numeric correlations
8. Area chart — cumulative subject averages by group
9. Count plot — test preparation counts
10. Violin plot — score density by gender

## Filters
- Multi-select filters for gender, group, parental education, lunch, and test preparation
- Numeric average-score range slider
- Keyword search
- Reset button
All charts use the same filtered DataFrame. The source dataset has no date/time column, so a date-range filter is not applicable.

## Deployment
Push the complete project folder to a GitHub repository. On https://share.streamlit.io choose **New app**, select the repository, branch `main`, and main file `app.py`.

## Video demo checklist
Record a 5–10 minute screen recording showing: project folders, notebook, dashboard, each chart (scroll down), filters updating charts, data table/download, and GitHub/live app URL.
