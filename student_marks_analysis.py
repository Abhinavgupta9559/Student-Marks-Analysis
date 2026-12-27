"""
Week 1 Internship Project: Analyze Student Marks Dataset
Tools: Python, Pandas, NumPy
Run: python student_marks_analysis.py
Keep StudentsPerformance.csv in the same folder.
"""
import pandas as pd
import numpy as np
from pathlib import Path

DATA_FILE = Path("StudentsPerformance.csv")
DATA_URL = "https://raw.githubusercontent.com/ApnaClassroom/Dataset/main/Students%20Performance.csv"

# Load the CSV file. If it is not present locally, try the public dataset URL.
if DATA_FILE.exists():
    df = pd.read_csv(DATA_FILE)
else:
    print("Local CSV not found. Trying the public dataset URL...")
    df = pd.read_csv(DATA_URL)

print("\n--- ORIGINAL DATA ---")
print(df.head())
print("\nDataset shape (rows, columns):", df.shape)
print("\nColumn information:")
df.info()

# Standardize column names by removing accidental leading/trailing spaces.
df.columns = df.columns.str.strip()

# Convert score columns to numeric values; invalid values become missing (NaN).
score_columns = ["math score", "reading score", "writing score"]
for column in score_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

print("\n--- MISSING VALUES BEFORE CLEANING ---")
print(df.isnull().sum())

# Fill missing numeric scores with their respective column medians.
for column in score_columns:
    df[column] = df[column].fillna(df[column].median())

# Fill missing categorical values with the most frequent value (mode).
categorical_columns = df.select_dtypes(include="object").columns
for column in categorical_columns:
    if df[column].isnull().any():
        df[column] = df[column].fillna(df[column].mode()[0])

# Remove duplicate rows, if any.
duplicate_count = int(df.duplicated().sum())
df = df.drop_duplicates().reset_index(drop=True)

print("\n--- DATA CLEANING SUMMARY ---")
print("Duplicate rows removed:", duplicate_count)
print("Missing values after cleaning:")
print(df.isnull().sum())

# NumPy is used to calculate an overall average score for each student.
df["average score"] = np.mean(
    df[score_columns].to_numpy(dtype=float), axis=1
).round(2)

# Required subject-wise statistics.
summary = pd.DataFrame({
    "Average": df[score_columns].mean(),
    "Maximum": df[score_columns].max(),
    "Minimum": df[score_columns].min()
}).round(2)

print("\n--- SUBJECT-WISE SCORE SUMMARY ---")
print(summary)

print("\n--- OVERALL STUDENT PERFORMANCE ---")
print("Average of all student subject scores:", round(df[score_columns].to_numpy().mean(), 2))
print("Highest individual subject score:", int(df[score_columns].to_numpy().max()))
print("Lowest individual subject score:", int(df[score_columns].to_numpy().min()))

print("\n--- TOP 5 STUDENTS BY AVERAGE SCORE ---")
print(df.nlargest(5, "average score")[["gender", *score_columns, "average score"]])

# Save cleaned data and summary so the results can be submitted.
df.to_csv("cleaned_student_marks.csv", index=False)
summary.to_csv("subject_score_summary.csv")
print("\nFiles saved: cleaned_student_marks.csv, subject_score_summary.csv")
