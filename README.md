# PlaceMux Phase 2 — Task 14

## End-to-End Status Tracking & Parsing into Ontology

### Overview

Task 14 focuses on feeding parsed candidate and job skills into a shared skill ontology. The implementation demonstrates a real-data parsing pipeline that extracts skills, maps them to canonical ontology concepts, persists the results, and uses the ontology-linked skills in an end-to-end candidate-to-job matching demonstration.

The implementation is designed to be explainable and measurable rather than relying only on a successful execution message.

### Task Objective

The primary objective is:

> Feed parsed skills into the ontology.

The completed pipeline demonstrates:

```text
Resume / Job Data
      ↓
Skill Parsing
      ↓
Ontology Mapping
      ↓
Canonical Skills
      ↓
Candidate–Job Skill Comparison
      ↓
Match Score
      ↓
Plain-English Explanation
      ↓
Persisted Output
```

---

## Project Structure

```text
placemux task 2n/
│
├── data/
│   ├── Resume.csv
│   └── jobs.csv
│
├── ontology/
│   └── skill_ontology.json
│
├── outputs/
│   ├── parsed_resume_skills.json
│   ├── parsed_job_skills.json
│   ├── ontology_metrics.json
│   └── end_to_end_match.json
│
├── parser.py
├── ontology_mapper.py
├── build_ontology.py
├── analyze_skills.py
├── pipeline.py
├── test_ontology.py
├── end_to_end_demo.py
├── test_edge_cases.py
├── inspect_data.py
├── README.md
└── .gitignore
```

---

## Data Used

The implementation uses real-shaped PlaceMux datasets:

* Resume dataset: 2,484 resume records
* Job dataset: 1,167 job records
* Job skill vocabulary: 4,984 unique skills
* Total skill occurrences analyzed from jobs: 20,833

The ontology vocabulary is generated from the real job skill data and persisted in:

```text
ontology/skill_ontology.json
```

---

## Ontology Construction

The ontology is built from the real `jobs.csv` skill vocabulary.

The process is:

```text
jobs.csv
   ↓
Extract job_skill_set
   ↓
Normalize skill terms
   ↓
Count skill frequency
   ↓
Build ontology vocabulary
   ↓
Persist skill ontology
```

The resulting ontology contains:

```text
4,984 unique skills
```

The most frequent skills include communication, problem solving, adaptability, teamwork, collaboration, leadership, time management, interpersonal skills, customer service, and relationship building.

---

## Parsing and Ontology Mapping

The parser processes resume text and job skill sets.

For resumes:

```text
Resume Text
    ↓
Skill Extraction
    ↓
Ontology Mapping
    ↓
Canonical Candidate Skills
```

For jobs:

```text
Job Skill Set
    ↓
Skill Normalization
    ↓
Ontology Mapping
    ↓
Canonical Job Skills
```

The ontology allows different representations to be mapped to canonical concepts.

Example:

```text
react.js → React
javascript → JavaScript
python → Python
```

This provides a consistent skill representation for downstream matching.

---

## Real-Data Evaluation

The real-data pipeline was executed using the Resume and Jobs datasets.

Results from the evaluated sample:

```text
Resumes Processed: 20
Jobs Processed: 20

Total Skills Processed: 1,416
Total Skills Mapped: 1,410

Ontology Mapping Coverage: 99.58%
```

The initial ontology experiment produced:

```text
Initial Mapping Coverage: 3.02%
```

After constructing the ontology from the real job skill vocabulary:

```text
Final Mapping Coverage: 99.58%
```

This represents an improvement of:

```text
+96.56 percentage points
```

The metric is reported as **ontology mapping coverage**, meaning the percentage of extracted skill terms that were successfully mapped to an ontology concept in the evaluated sample. It is not presented as overall parsing accuracy.

---

## End-to-End Demonstration

The end-to-end demo connects the ontology-linked candidate skills and job skills.

The demonstrated flow is:

```text
Candidate Resume
      ↓
Parsed Skills
      ↓
Canonical Candidate Skills
      ↓
Job Skill Requirements
      ↓
Canonical Job Skills
      ↓
Skill Comparison
      ↓
Match Score
      ↓
Explanation
```

A real example was demonstrated using:

```text
Candidate ID: 0
Job ID: 3902668440
Job Title: Sr Human Resource Generalist
```

The system identified:

```text
Matched Skills:
- Analytical Skills
- Employee Relations
```

The resulting score was:

```text
Match Score: 7.41%
```

The explanation stated that the candidate matched:

```text
2 of 27 required ontology skills
```

The system also listed the job requirements that were not found in the candidate's canonical ontology skills.

This demonstrates that the system can explain not only the score, but also the skills contributing to the result.

---

## Persisted Outputs

The pipeline generates:

```text
outputs/parsed_resume_skills.json
```

Contains parsed resume skills, ontology mappings, and canonical candidate skills.

```text
outputs/parsed_job_skills.json
```

Contains raw job skills, ontology mappings, and canonical job skills.

```text
outputs/ontology_metrics.json
```

Contains real-data ontology mapping metrics.

```text
outputs/end_to_end_match.json
```

Contains the candidate-job matching result, matched skills, missing skills, and match score.

---

## Failure and Edge-Case Handling

The implementation includes verification for:

* Normal resume input
* Empty input
* `None` input
* Unknown or unsupported skill terms
* Mixed known and unknown skills
* Duplicate skills
* Malformed or HTML-like text

The parser handles empty and invalid inputs without crashing and removes duplicate skill detections before producing canonical skill results.

The edge-case test suite is executed using:

```bash
python test_edge_cases.py
```

---

## How to Run

### 1. Build the real-data ontology

```bash
python build_ontology.py
```

### 2. Run the ontology parsing test

```bash
python test_ontology.py
```

### 3. Run the real-data pipeline

```bash
python pipeline.py
```

### 4. Run the end-to-end matching demonstration

```bash
python end_to_end_demo.py
```

### 5. Run failure and edge-case verification

```bash
python test_edge_cases.py
```

---

## Verification Summary

| Requirement                     | Status |
| ------------------------------- | ------ |
| Parsed skills feed the ontology | PASS   |
| Real resume data processed      | PASS   |
| Real job data processed         | PASS   |
| Real-data ontology built        | PASS   |
| Canonical skill mapping         | PASS   |
| Persisted ontology outputs      | PASS   |
| End-to-end candidate-job flow   | PASS   |
| Match score generated           | PASS   |
| Plain-English explanation       | PASS   |
| Failure and edge-case handling  | PASS   |

---

## Definition of Done

The Task 14 definition of done is satisfied by demonstrating that:

1. Parsed skills feed the ontology.
2. Parsing into ontology is persisted and real.
3. The workflow is demoable end-to-end.
4. Real-data metrics are recorded.
5. Candidate and job skills can be compared using canonical ontology concepts.
6. The resulting match can be explained using matched and missing skills.
7. Failure and edge cases are explicitly tested.
