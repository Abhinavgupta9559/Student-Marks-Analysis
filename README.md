# Week 1 Internship Project – Analyze Student Marks Dataset

## Objective
Practice Python for Data Science using Pandas, NumPy, and basic data cleaning.

## Dataset
**Students Performance in Exams** (Kaggle dataset). It contains student demographic/category fields and math, reading, and writing scores.

Download `StudentsPerformance.csv` from:
https://www.kaggle.com/datasets/spscientist/students-performance-in-exams

The Python script and notebook can also try loading a public mirror automatically if the CSV is not in the project folder and internet is available.

## Tasks completed
1. Load and inspect the student marks dataset with Pandas.
2. Check missing values.
3. Convert subject scores to numeric values.
4. Fill missing score values with each subject's median.
5. Fill missing categorical values with each column's mode.
6. Remove duplicate rows.
7. Use NumPy to calculate each student's average score.
8. Calculate average, maximum, and minimum for Math, Reading, and Writing.
9. Display results and export cleaned data and summary CSV files.

## Requirements
- Python 3.9+
- pandas
- numpy
- jupyter (only if using the notebook)

Install:
```bash
pip install pandas numpy jupyter
```

## Run in VS Code / terminal
1. Put `StudentsPerformance.csv` in this folder (or ensure internet is available for the automatic public-mirror fallback).
2. Open terminal in this folder.
3. Run:
```bash
python student_marks_analysis.py
```

## Run the notebook
Open `Week1_Student_Marks_Analysis.ipynb` in Jupyter Notebook or VS Code and run all cells from top to bottom.

## Output files
- `cleaned_student_marks.csv` – cleaned dataset with an added average score column.
- `subject_score_summary.csv` – subject-wise average, maximum, and minimum.

## Important note
Do not claim that missing values were found if the dataset reports zero missing values. The notebook/script prints the actual missing-value counts and reports the cleaning performed. The original Kaggle dataset commonly has 1,000 records and 8 columns, but always use the actual shape printed by your downloaded file.
