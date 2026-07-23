import json
from pathlib import Path


def load_json(file_path):
    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as file:
        return json.load(file)


def calculate_match(
    candidate_skills,
    job_skills
):

    candidate_set = {
        skill.lower().strip()
        for skill in candidate_skills
    }

    job_set = {
        skill.lower().strip()
        for skill in job_skills
    }

    matched_skills = sorted(
        candidate_set.intersection(
            job_set
        )
    )

    missing_skills = sorted(
        job_set.difference(
            candidate_set
        )
    )

    if len(job_set) > 0:

        match_score = (
            len(matched_skills)
            / len(job_set)
        ) * 100

    else:

        match_score = 0

    return {
        "matched_skills":
            matched_skills,

        "missing_skills":
            missing_skills,

        "match_score":
            round(
                match_score,
                2
            )
    }


def generate_explanation(
    result
):

    matched = result[
        "matched_skills"
    ]

    missing = result[
        "missing_skills"
    ]

    score = result[
        "match_score"
    ]

    if score >= 80:

        status = "STRONG MATCH"

    elif score >= 60:

        status = "GOOD MATCH"

    elif score >= 40:

        status = "PARTIAL MATCH"

    else:

        status = "LOW MATCH"

    print("\n" + "=" * 70)

    print(
        "PLAIN-ENGLISH MATCH EXPLANATION"
    )

    print("=" * 70)

    print(
        f"\nMatch Score: {score}%"
    )

    print(
        f"Match Status: {status}"
    )

    print(
        "\nWhy this match was generated:"
    )

    if matched:

        print(
            "\nCandidate skills matching "
            "job requirements:"
        )

        for skill in matched:

            print(
                f"- {skill}"
            )

    else:

        print(
            "\nNo matching ontology skills "
            "were found."
        )

    if missing:

        print(
            "\nJob skills not found in "
            "candidate ontology skills:"
        )

        for skill in missing[:20]:

            print(
                f"- {skill}"
            )

        if len(missing) > 20:

            print(
                f"... and "
                f"{len(missing) - 20} more"
            )

    print(
        "\nExplanation:"
    )

    print(
        f"The candidate matches "
        f"{len(matched)} of "
        f"{len(matched) + len(missing)} "
        f"required ontology skills."
    )

    print(
        "The score is calculated from "
        "the proportion of required job "
        "skills covered by the candidate."
    )


def main():

    print("=" * 70)

    print(
        "PLACEMUX TASK 14"
    )

    print(
        "END-TO-END PARSING + ONTOLOGY + MATCHING"
    )

    print("=" * 70)

    resume_file = Path(
        "outputs/parsed_resume_skills.json"
    )

    job_file = Path(
        "outputs/parsed_job_skills.json"
    )

    resume_results = load_json(
        resume_file
    )

    job_results = load_json(
        job_file
    )

    if not resume_results:

        print(
            "ERROR: No resume results found."
        )

        return

    if not job_results:

        print(
            "ERROR: No job results found."
        )

        return

    candidate = resume_results[0]

    job = job_results[0]

    candidate_skills = candidate[
        "canonical_skills"
    ]

    job_skills = job[
        "canonical_job_skills"
    ]

    print(
        f"\nCandidate ID: "
        f"{candidate['candidate_id']}"
    )

    print(
        f"Job ID: "
        f"{job['job_id']}"
    )

    print(
        f"Job Title: "
        f"{job['job_title']}"
    )

    print(
        "\nCandidate Canonical Skills:"
    )

    for skill in candidate_skills:

        print(
            f"- {skill}"
        )

    print(
        "\nJob Canonical Skills:"
    )

    for skill in job_skills:

        print(
            f"- {skill}"
        )

    result = calculate_match(
        candidate_skills,
        job_skills
    )

    generate_explanation(
        result
    )

    output = {
        "candidate_id":
            candidate[
                "candidate_id"
            ],

        "job_id":
            job[
                "job_id"
            ],

        "job_title":
            job[
                "job_title"
            ],

        "candidate_canonical_skills":
            candidate_skills,

        "job_canonical_skills":
            job_skills,

        "matched_skills":
            result[
                "matched_skills"
            ],

        "missing_skills":
            result[
                "missing_skills"
            ],

        "match_score":
            result[
                "match_score"
            ]
    }

    output_path = Path(
        "outputs/end_to_end_match.json"
    )

    with open(
        output_path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            output,
            file,
            indent=4,
            ensure_ascii=False
        )

    print(
        "\nEnd-to-end result saved to:"
    )

    print(
        output_path
    )

    print(
        "\nSTATUS: SUCCESS"
    )


if __name__ == "__main__":

    main()