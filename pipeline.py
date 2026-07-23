import ast
import json
from pathlib import Path

import pandas as pd

from ontology_mapper import SkillOntology
from parser import SkillParser


class Task14Pipeline:

    def __init__(
        self,
        resume_path="data/Resume.csv",
        jobs_path="data/jobs.csv",
        ontology_path="ontology/skill_ontology.json"
    ):
        self.resume_path = Path(resume_path)
        self.jobs_path = Path(jobs_path)

        self.ontology = SkillOntology(ontology_path)
        self.parser = SkillParser(self.ontology)

    def load_data(self):
        print("Loading datasets...")

        resumes = pd.read_csv(self.resume_path)
        jobs = pd.read_csv(self.jobs_path)

        print(f"Resumes loaded: {len(resumes)}")
        print(f"Jobs loaded: {len(jobs)}")

        return resumes, jobs

    def find_resume_text_column(self, resumes):
        possible_columns = [
            "Resume_str",
            "resume_str",
            "resume",
            "resume_text",
            "Resume",
            "text"
        ]

        for column in possible_columns:
            if column in resumes.columns:
                return column

        raise ValueError(
            "Could not find resume text column. "
            f"Available columns: {list(resumes.columns)}"
        )

    def parse_job_skill_set(self, value):
        if value is None:
            return []

        if isinstance(value, float) and pd.isna(value):
            return []

        if isinstance(value, list):
            return value

        value = str(value).strip()

        if not value:
            return []

        try:
            parsed = ast.literal_eval(value)

            if isinstance(parsed, list):
                return parsed

        except (ValueError, SyntaxError):
            pass

        return [
            skill.strip()
            for skill in value.split(",")
            if skill.strip()
        ]

    def process_resume(self, row, resume_text_column):
        resume_text = row.get(resume_text_column, "")

        result = self.parser.parse_and_map(resume_text)

        return {
            "candidate_id": row.name,
            "parsed_skills": result["parsed_skills"],
            "canonical_skills": result["canonical_skills"],
            "ontology_mappings": result["ontology_mappings"]
        }

    def process_job(self, row):
        raw_skills = self.parse_job_skill_set(
            row.get("job_skill_set", [])
        )

        result = self.parser.map_skill_list(raw_skills)

        return {
            "job_id": row.get("job_id", row.name),
            "job_title": row.get("job_title", ""),
            "raw_job_skills": result["parsed_skills"],
            "canonical_job_skills": result["canonical_skills"],
            "ontology_mappings": result["ontology_mappings"]
        }

    def process_resumes(self, resumes, limit=100):
        resume_text_column = self.find_resume_text_column(resumes)

        sample = resumes.head(limit)

        results = []

        print("\nProcessing resumes...")

        for _, row in sample.iterrows():
            result = self.process_resume(
                row,
                resume_text_column
            )

            results.append(result)

        return results

    def process_jobs(self, jobs, limit=100):
        sample = jobs.head(limit)

        results = []

        print("Processing jobs...")

        for _, row in sample.iterrows():
            result = self.process_job(row)

            results.append(result)

        return results

    def calculate_metrics(self, resume_results, job_results):
        total_resume_skills = 0
        mapped_resume_skills = 0

        for result in resume_results:
            total_resume_skills += len(result["parsed_skills"])

            mapped_resume_skills += len(
                result["canonical_skills"]
            )

        total_job_skills = 0
        mapped_job_skills = 0

        for result in job_results:
            total_job_skills += len(
                result["raw_job_skills"]
            )

            mapped_job_skills += len(
                result["canonical_job_skills"]
            )

        total_skills = (
            total_resume_skills
            + total_job_skills
        )

        mapped_skills = (
            mapped_resume_skills
            + mapped_job_skills
        )

        if total_skills > 0:
            mapping_rate = (
                mapped_skills / total_skills
            ) * 100
        else:
            mapping_rate = 0

        return {
            "resumes_processed": len(resume_results),
            "jobs_processed": len(job_results),
            "resume_skills_extracted": total_resume_skills,
            "resume_skills_mapped": mapped_resume_skills,
            "job_skills_extracted": total_job_skills,
            "job_skills_mapped": mapped_job_skills,
            "total_skills_processed": total_skills,
            "total_skills_mapped": mapped_skills,
            "ontology_mapping_rate": round(
                mapping_rate,
                2
            )
        }

    def save_outputs(
        self,
        resume_results,
        job_results,
        metrics
    ):
        output_dir = Path("outputs")
        output_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(
            output_dir / "parsed_resume_skills.json",
            "w",
            encoding="utf-8"
        ) as file:
            json.dump(
                resume_results,
                file,
                indent=4,
                ensure_ascii=False
            )

        with open(
            output_dir / "parsed_job_skills.json",
            "w",
            encoding="utf-8"
        ) as file:
            json.dump(
                job_results,
                file,
                indent=4,
                ensure_ascii=False
            )

        with open(
            output_dir / "ontology_metrics.json",
            "w",
            encoding="utf-8"
        ) as file:
            json.dump(
                metrics,
                file,
                indent=4
            )

        print("\nOutputs saved successfully.")

    def run(self):
        print("=" * 70)
        print("PLACEMUX TASK 14")
        print("END-TO-END PARSING INTO ONTOLOGY")
        print("=" * 70)

        resumes, jobs = self.load_data()

        resume_results = self.process_resumes(
            resumes,
            limit=20
        )

        job_results = self.process_jobs(
            jobs,
            limit=20
        )

        metrics = self.calculate_metrics(
            resume_results,
            job_results
        )

        self.save_outputs(
            resume_results,
            job_results,
            metrics
        )

        print("\n" + "=" * 70)
        print("ONTOLOGY PIPELINE RESULTS")
        print("=" * 70)

        for key, value in metrics.items():
            print(
                f"{key.replace('_', ' ').title()}: {value}"
            )

        print("=" * 70)
        print("STATUS: SUCCESS")
        print("=" * 70)


if __name__ == "__main__":
    pipeline = Task14Pipeline()
    pipeline.run()