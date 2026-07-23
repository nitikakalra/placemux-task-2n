import ast
import json
import re
from pathlib import Path

import pandas as pd


def normalize_skill(skill):
    skill = str(skill).lower().strip()

    skill = re.sub(r"\s+", " ", skill)

    return skill


def parse_skill_set(value):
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


def main():

    print("=" * 70)
    print("PLACEMUX TASK 14")
    print("BUILDING REAL-DATA SKILL ONTOLOGY")
    print("=" * 70)

    jobs_path = Path("data/jobs.csv")
    ontology_path = Path(
        "ontology/skill_ontology.json"
    )

    jobs = pd.read_csv(jobs_path)

    print(f"\nJobs loaded: {len(jobs)}")

    skill_frequency = {}

    for value in jobs["job_skill_set"]:

        skills = parse_skill_set(value)

        for skill in skills:

            normalized = normalize_skill(skill)

            if not normalized:
                continue

            if normalized not in skill_frequency:
                skill_frequency[normalized] = 0

            skill_frequency[normalized] += 1

    print(
        f"Unique skills discovered: "
        f"{len(skill_frequency)}"
    )

    existing_ontology = {}

    if ontology_path.exists():

        with open(
            ontology_path,
            "r",
            encoding="utf-8"
        ) as file:

            existing_data = json.load(file)

            existing_ontology = existing_data.get(
                "skills",
                {}
            )

    skills = {}

    for skill, frequency in sorted(
        skill_frequency.items()
    ):

        skill_id = skill

        existing_entry = existing_ontology.get(
            skill_id,
            {}
        )

        canonical_name = existing_entry.get(
            "canonical_name",
            skill.title()
        )

        category = existing_entry.get(
            "category",
            "General Skill"
        )

        aliases = existing_entry.get(
            "aliases",
            []
        )

        if skill not in aliases:
            aliases.append(skill)

        skills[skill_id] = {
            "canonical_name": canonical_name,
            "category": category,
            "aliases": sorted(
                list(set(aliases))
            ),
            "frequency": frequency,
            "source": "jobs.csv"
        }

    ontology = {
        "metadata": {
            "name": "PlaceMux Real-Data Skill Ontology",
            "version": "1.0",
            "source": "jobs.csv",
            "job_count": len(jobs),
            "unique_skill_count": len(skills)
        },
        "skills": skills
    }

    ontology_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        ontology_path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            ontology,
            file,
            indent=4,
            ensure_ascii=False
        )

    print(
        f"\nOntology saved to: "
        f"{ontology_path}"
    )

    print(
        f"Ontology skill count: "
        f"{len(skills)}"
    )

    print("\nTop 20 Ontology Skills:")

    top_skills = sorted(
        skill_frequency.items(),
        key=lambda item: item[1],
        reverse=True
    )[:20]

    for index, (skill, frequency) in enumerate(
        top_skills,
        start=1
    ):

        print(
            f"{index:2}. "
            f"{skill:<40} "
            f"frequency={frequency}"
        )

    print("\nSTATUS: SUCCESS")


if __name__ == "__main__":
    main()