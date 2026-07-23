import re


class SkillParser:

    def __init__(self, ontology):
        self.ontology = ontology

        self.alias_lookup = {}

        self.max_alias_words = 1

        self.build_alias_lookup()

    def normalize_text(self, text):

        text = str(text).lower()

        text = text.replace(
            "&",
            " and "
        )

        text = re.sub(
            r"[^a-z0-9+#.\- ]+",
            " ",
            text
        )

        text = re.sub(
            r"\s+",
            " ",
            text
        )

        return text.strip()

    def build_alias_lookup(self):

        for skill_id, skill_data in self.ontology.skills.items():

            aliases = list(
                skill_data.get(
                    "aliases",
                    []
                )
            )

            canonical_name = skill_data.get(
                "canonical_name"
            )

            if canonical_name:
                aliases.append(
                    canonical_name
                )

            for alias in aliases:

                if not alias:
                    continue

                normalized_alias = (
                    self.normalize_text(
                        alias
                    )
                )

                if not normalized_alias:
                    continue

                self.alias_lookup[
                    normalized_alias
                ] = alias

                word_count = len(
                    normalized_alias.split()
                )

                self.max_alias_words = max(
                    self.max_alias_words,
                    word_count
                )

    def extract_skills(
        self,
        text
    ):

        if text is None:
            return []

        if not isinstance(
            text,
            str
        ):
            text = str(text)

        if not text.strip():
            return []

        normalized_text = (
            self.normalize_text(
                text
            )
        )

        words = normalized_text.split()

        detected_skills = []

        seen = set()

        total_words = len(
            words
        )

        for start in range(
            total_words
        ):

            for phrase_length in range(
                1,
                min(
                    self.max_alias_words,
                    total_words - start
                ) + 1
            ):

                phrase = " ".join(
                    words[
                        start:
                        start + phrase_length
                    ]
                )

                if phrase in self.alias_lookup:

                    if phrase not in seen:

                        detected_skills.append(
                            phrase
                        )

                        seen.add(
                            phrase
                        )

        return detected_skills

    def parse_and_map(
        self,
        text
    ):

        parsed_skills = (
            self.extract_skills(
                text
            )
        )

        mapped_skills = (
            self.ontology.map_skills(
                parsed_skills
            )
        )

        canonical_skills = [
            item[
                "canonical_skill"
            ]
            for item in mapped_skills
            if item[
                "mapping_status"
            ] == "MAPPED"
        ]

        return {
            "parsed_skills":
                parsed_skills,

            "ontology_mappings":
                mapped_skills,

            "canonical_skills":
                list(
                    dict.fromkeys(
                        canonical_skills
                    )
                )
        }

    def map_skill_list(
        self,
        skills
    ):

        if skills is None:

            return {
                "parsed_skills": [],
                "ontology_mappings": [],
                "canonical_skills": []
            }

        if isinstance(
            skills,
            str
        ):

            skills = [
                skills
            ]

        cleaned_skills = []

        for skill in skills:

            if skill is None:
                continue

            skill = str(
                skill
            ).strip()

            if skill:

                cleaned_skills.append(
                    skill
                )

        mapped_skills = (
            self.ontology.map_skills(
                cleaned_skills
            )
        )

        canonical_skills = [
            item[
                "canonical_skill"
            ]
            for item in mapped_skills
            if item[
                "mapping_status"
            ] == "MAPPED"
        ]

        return {
            "parsed_skills":
                cleaned_skills,

            "ontology_mappings":
                mapped_skills,

            "canonical_skills":
                list(
                    dict.fromkeys(
                        canonical_skills
                    )
                )
        }