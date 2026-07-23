import json
import re
from pathlib import Path


class SkillOntology:
    def __init__(self, ontology_path="ontology/skill_ontology.json"):
        self.ontology_path = Path(ontology_path)
        self.skills = {}
        self.alias_to_skill = {}

        self.load_ontology()

    def load_ontology(self):
        if not self.ontology_path.exists():
            raise FileNotFoundError(
                f"Ontology file not found: {self.ontology_path}"
            )

        with open(self.ontology_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        self.skills = data.get("skills", {})

        for skill_id, skill_data in self.skills.items():
            canonical_name = skill_data["canonical_name"]

            aliases = skill_data.get("aliases", [])
            aliases.append(canonical_name)

            for alias in aliases:
                normalized_alias = self.normalize_text(alias)
                self.alias_to_skill[normalized_alias] = skill_id

    @staticmethod
    def normalize_text(text):
        text = str(text).lower().strip()
        text = re.sub(r"\s+", " ", text)
        return text

    def map_skill(self, skill):
        normalized_skill = self.normalize_text(skill)

        if normalized_skill in self.alias_to_skill:
            skill_id = self.alias_to_skill[normalized_skill]
            skill_data = self.skills[skill_id]

            return {
                "raw_skill": skill,
                "canonical_skill": skill_data["canonical_name"],
                "skill_id": skill_id,
                "category": skill_data["category"],
                "mapping_status": "MAPPED",
                "mapping_method": "ALIAS_MATCH"
            }

        return {
            "raw_skill": skill,
            "canonical_skill": None,
            "skill_id": None,
            "category": None,
            "mapping_status": "UNMAPPED",
            "mapping_method": "NO_ONTOLOGY_MATCH"
        }

    def map_skills(self, skills):
        results = []

        seen = set()

        for skill in skills:
            if not skill:
                continue

            normalized = self.normalize_text(skill)

            if normalized in seen:
                continue

            seen.add(normalized)

            results.append(self.map_skill(skill))

        return results

    def get_canonical_skills(self, skills):
        mappings = self.map_skills(skills)

        return [
            item["canonical_skill"]
            for item in mappings
            if item["mapping_status"] == "MAPPED"
        ]