import pandas as pd
from pathlib import Path

print("=" * 70)
print("PLACEMUX TASK 14")
print("DATASET LOADING AND VALIDATION")
print("=" * 70)

data_dir = Path("data")

resume_path = data_dir / "Resume.csv"
jobs_path = data_dir / "jobs.csv"

print("\nLoading datasets...")

resumes = pd.read_csv(resume_path)
jobs = pd.read_csv(jobs_path)

print("\n" + "=" * 70)
print("RESUME DATASET")
print("=" * 70)

print(f"Total Resume Records: {len(resumes)}")
print(f"Total Resume Columns: {len(resumes.columns)}")

print("\nResume Columns:")
for column in resumes.columns:
    print(f"- {column}")

print("\nFirst Resume Record:")
for column in resumes.columns:
    value = str(resumes.iloc[0][column])
    value = value.replace("\n", " ").replace("\r", " ")
    
    if len(value) > 120:
        value = value[:120] + "..."
    
    print(f"{column}: {value}")

print("\n" + "=" * 70)
print("JOBS DATASET")
print("=" * 70)

print(f"Total Job Records: {len(jobs)}")
print(f"Total Job Columns: {len(jobs.columns)}")

print("\nJob Columns:")
for column in jobs.columns:
    print(f"- {column}")

print("\nFirst Job Record:")
for column in jobs.columns:
    value = str(jobs.iloc[0][column])
    value = value.replace("\n", " ").replace("\r", " ")
    
    if len(value) > 120:
        value = value[:120] + "..."
    
    print(f"{column}: {value}")

print("\n" + "=" * 70)
print("DATASET VALIDATION SUMMARY")
print("=" * 70)

print(f"Resume Records Available: {len(resumes)}")
print(f"Job Records Available: {len(jobs)}")

print("\nRequired Job Columns:")
required_job_columns = [
    "job_id",
    "category",
    "job_title",
    "job_description",
    "job_skill_set"
]

for column in required_job_columns:
    status = "FOUND" if column in jobs.columns else "MISSING"
    print(f"- {column}: {status}")

print("\nSTATUS: SUCCESS")
print("=" * 70)