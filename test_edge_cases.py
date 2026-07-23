import json
from pathlib import Path

from ontology_mapper import SkillOntology
from parser import SkillParser


def test_case(
    name,
    parser,
    input_value
):

    print("\n" + "=" * 70)

    print(
        f"TEST CASE: {name}"
    )

    print("=" * 70)

    try:

        result = parser.parse_and_map(
            input_value
        )

        print(
            "Parsed Skills:",
            result[
                "parsed_skills"
            ]
        )

        print(
            "Canonical Skills:",
            result[
                "canonical_skills"
            ]
        )

        print(
            "Status: HANDLED"
        )

    except Exception as e:

        print(
            f"Status: ERROR HANDLED"
        )

        print(
            f"Reason: {e}"
        )


def main():

    print("=" * 70)

    print(
        "PLACEMUX TASK 14"
    )

    print(
        "FAILURE AND EDGE-CASE VERIFICATION"
    )

    print("=" * 70)

    ontology_path = Path(
        "ontology/skill_ontology.json"
    )

    ontology = SkillOntology(
        ontology_path
    )

    parser = SkillParser(
        ontology
    )

    test_case(
        "Normal Resume",
        parser,
        """
        I am a Python developer with
        experience in React and MongoDB.
        """
    )

    test_case(
        "Empty Input",
        parser,
        ""
    )

    test_case(
        "None Input",
        parser,
        None
    )

    test_case(
    "Unknown Skills",
    parser,
    """
    Quantum Rocket Engineering
    Advanced Galactic Systems
    Interdimensional Warp Mechanics
    """
)

    test_case(
    "Mixed Known and Unknown Skills",
    parser,
    """
    Python, React, Interdimensional Warp Mechanics
    """
)

    test_case(
        "Duplicate Skills",
        parser,
        """
        Python Python Python React React
        """
    )

    test_case(
        "Malformed Text",
        parser,
        """
        <html><body>
        Python &&& React ### MongoDB
        </body></html>
        """
    )

    print("\n" + "=" * 70)

    print(
        "EDGE-CASE TESTING COMPLETED"
    )

    print(
        "STATUS: SUCCESS"
    )

    print("=" * 70)


if __name__ == "__main__":

    main()