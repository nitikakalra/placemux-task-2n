from ontology_mapper import SkillOntology
from parser import SkillParser


def main():
    ontology = SkillOntology()
    parser = SkillParser(ontology)

    sample_text = """
    I am a full stack developer with experience in React.js,
    NodeJS, MongoDB, JavaScript and GitHub.
    I have also worked with Python and machine learning.
    """

    result = parser.parse_and_map(sample_text)

    print("=" * 60)
    print("TASK 14 - PARSING INTO ONTOLOGY TEST")
    print("=" * 60)

    print("\nInput Text:")
    print(sample_text.strip())

    print("\nParsed Skills:")
    for skill in result["parsed_skills"]:
        print(f"- {skill}")

    print("\nOntology Mappings:")

    for mapping in result["ontology_mappings"]:
        print(
            f"- {mapping['raw_skill']} "
            f"-> {mapping['canonical_skill']} "
            f"| Category: {mapping['category']} "
            f"| Status: {mapping['mapping_status']}"
        )

    print("\nCanonical Skills:")
    for skill in result["canonical_skills"]:
        print(f"- {skill}")

    print("\nStatus: SUCCESS")


if __name__ == "__main__":
    main()