"""
jd_parser.py

Parses the Job Description and extracts:

1. Full JD Text
2. Required Skills
3. Preferred Skills
4. Disqualifiers
5. Location Requirements
6. Experience Requirements

Used by:
main.py
semantic_features.py
skill_features.py
"""

import os
import re

from docx import Document

from config import (
    CORE_AI_SKILLS,
    PREFERRED_LOCATIONS
)


class JDParser:

    def __init__(self):

        self.required_skills = []
        self.preferred_skills = []
        self.disqualifiers = []

    # =====================================================
    # LOAD JD
    # =====================================================

    def load_job_description(
        self,
        file_path: str
    ) -> str:

        """
        Supports:
        - .md
        - .txt
        - .docx
        """

        if not os.path.exists(file_path):

            raise FileNotFoundError(
                f"JD file not found: {file_path}"
            )

        extension = file_path.lower().split(".")[-1]

        if extension == "md":

            return self._load_text(
                file_path
            )

        elif extension == "txt":

            return self._load_text(
                file_path
            )

        elif extension == "docx":

            return self._load_docx(
                file_path
            )

        else:

            raise ValueError(
                f"Unsupported JD format: {extension}"
            )

    # =====================================================
    # LOAD TEXT FILE
    # =====================================================

    def _load_text(
        self,
        file_path: str
    ) -> str:

        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as file:

            text = file.read()

        return text

    # =====================================================
    # LOAD DOCX
    # =====================================================

    def _load_docx(
        self,
        file_path: str
    ) -> str:

        document = Document(
            file_path
        )

        paragraphs = []

        for para in document.paragraphs:

            if para.text.strip():

                paragraphs.append(
                    para.text.strip()
                )

        return "\n".join(
            paragraphs
        )

    # =====================================================
    # EXTRACT REQUIRED SKILLS
    # =====================================================

    def extract_required_skills(
        self,
        jd_text: str
    ):

        jd_lower = jd_text.lower()

        detected_skills = []

        for skill in CORE_AI_SKILLS:

            if skill.lower() in jd_lower:

                detected_skills.append(
                    skill
                )

        self.required_skills = sorted(
            list(set(detected_skills))
        )

        return self.required_skills

    # =====================================================
    # EXTRACT EXPERIENCE
    # =====================================================

    def extract_experience_range(
        self,
        jd_text: str
    ):

        """
        Example:
        Experience Required: 5–9 years
        """

        pattern = r"(\d+)\s*[-–]\s*(\d+)\s*years"

        match = re.search(
            pattern,
            jd_text.lower()
        )

        if match:

            return {

                "min":
                    int(match.group(1)),

                "max":
                    int(match.group(2))
            }

        return {

            "min": 0,
            "max": 50
        }

    # =====================================================
    # EXTRACT LOCATIONS
    # =====================================================

    def extract_locations(
        self,
        jd_text: str
    ):

        jd_lower = jd_text.lower()

        locations = []

        for city in PREFERRED_LOCATIONS:

            if city in jd_lower:

                locations.append(
                    city
                )

        return locations

    # =====================================================
    # EXTRACT DISQUALIFIERS
    # =====================================================

    def extract_disqualifiers(
        self,
        jd_text: str
    ):

        jd_lower = jd_text.lower()

        disqualifiers = []

        rules = [

            "pure research",

            "research-only",

            "langchain",

            "openai",

            "architecture",

            "tech lead",

            "manager",

            "academic labs",

            "research environments",

            "hasn't written production code",

            "under 12 months"
        ]

        for item in rules:

            if item in jd_lower:

                disqualifiers.append(
                    item
                )

        self.disqualifiers = (
            disqualifiers
        )

        return disqualifiers

    # =====================================================
    # BUILD JD SUMMARY
    # =====================================================

    def build_jd_summary(
        self,
        jd_text: str
    ):

        skills = self.extract_required_skills(
            jd_text
        )

        experience = (
            self.extract_experience_range(
                jd_text
            )
        )

        locations = (
            self.extract_locations(
                jd_text
            )
        )

        disqualifiers = (
            self.extract_disqualifiers(
                jd_text
            )
        )

        return {

            "required_skills":
                skills,

            "experience":
                experience,

            "locations":
                locations,

            "disqualifiers":
                disqualifiers
        }

    # =====================================================
    # QUICK DEBUG
    # =====================================================

    def print_summary(
        self,
        jd_text: str
    ):

        summary = (
            self.build_jd_summary(
                jd_text
            )
        )

        print("\n========== JD SUMMARY ==========\n")

        print(
            "Required Skills:"
        )

        for skill in summary[
            "required_skills"
        ]:

            print(
                f"  - {skill}"
            )

        print()

        print(
            "Experience:"
        )

        print(
            summary["experience"]
        )

        print()

        print(
            "Locations:"
        )

        print(
            summary["locations"]
        )

        print()

        print(
            "Disqualifiers:"
        )

        for item in summary[
            "disqualifiers"
        ]:

            print(
                f"  - {item}"
            )

        print(
            "\n===============================\n"
        )