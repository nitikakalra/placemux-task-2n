import ast
from collections import Counter

import pandas as pd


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
            return [
                str(skill).strip()
                for skill in parsed
                if str(skill).strip()
            ]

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
    print("REAL DATA SKILL VOCABULARY ANALYSIS")
    print("=" * 70)

    jobs = pd.read_csv("data/jobs.csv")

    print(f"\nTotal Jobs: {len(jobs)}")

    all_skills = []

    for value in jobs["job_skill_set"]:
        skills = parse_skill_set(value)
        all_skills.extend(skills)

    skill_counter = Counter(
        skill.lower().strip()
        for skill in all_skills
        if skill
    )

    print(f"Total Skill Occurrences: {len(all_skills)}")
    print(f"Unique Skills: {len(skill_counter)}")

    print("\nTop 100 Skills:")

    for index, (skill, count) in enumerate(
        skill_counter.most_common(100),
        start=1
    ):
        print(
            f"{index:3}. {skill:<50} {count}"
        )


if __name__ == "__main__":
    main()