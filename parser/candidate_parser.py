"""
candidate_parser.py

Loads and validates candidate profiles
from the Redrob challenge dataset.

Supports:
- .jsonl
- .jsonl.gz

Returns:
List[dict]
"""

import gzip
import json
from typing import List, Dict

from tqdm import tqdm


class CandidateParser:

    def __init__(self):
        pass

    # =====================================================
    # PUBLIC METHOD
    # =====================================================

    def load_candidates(
        self,
        file_path: str
    ) -> List[Dict]:

        """
        Load all candidates from dataset.

        Parameters
        ----------
        file_path : str

        Returns
        -------
        List[Dict]
        """

        if file_path.endswith(".gz"):
            return self._load_gzip_jsonl(
                file_path
            )

        return self._load_jsonl(
            file_path
        )

    # =====================================================
    # LOAD JSONL
    # =====================================================

    def _load_jsonl(
        self,
        file_path: str
    ) -> List[Dict]:

        candidates = []

        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as file:

            for line in tqdm(
                file,
                desc="Loading Candidates"
            ):

                line = line.strip()

                if not line:
                    continue

                try:

                    candidate = json.loads(
                        line
                    )

                    if self._validate_candidate(
                        candidate
                    ):
                        candidates.append(
                            candidate
                        )

                except Exception:
                    continue

        return candidates

    # =====================================================
    # LOAD GZIP JSONL
    # =====================================================

    def _load_gzip_jsonl(
        self,
        file_path: str
    ) -> List[Dict]:

        candidates = []

        with gzip.open(
            file_path,
            "rt",
            encoding="utf-8"
        ) as file:

            for line in tqdm(
                file,
                desc="Loading Candidates"
            ):

                line = line.strip()

                if not line:
                    continue

                try:

                    candidate = json.loads(
                        line
                    )

                    if self._validate_candidate(
                        candidate
                    ):
                        candidates.append(
                            candidate
                        )

                except Exception:
                    continue

        return candidates

    # =====================================================
    # VALIDATION
    # =====================================================

    def _validate_candidate(
        self,
        candidate: Dict
    ) -> bool:

        """
        Basic validation using
        challenge schema requirements.
        """

        required_fields = [

            "candidate_id",

            "profile",

            "career_history",

            "education",

            "skills",

            "redrob_signals",
        ]

        for field in required_fields:

            if field not in candidate:
                return False

        return True

    # =====================================================
    # PROFILE ACCESSORS
    # =====================================================

    def get_profile(
        self,
        candidate: Dict
    ) -> Dict:

        return candidate.get(
            "profile",
            {}
        )

    def get_career_history(
        self,
        candidate: Dict
    ) -> List[Dict]:

        return candidate.get(
            "career_history",
            []
        )

    def get_skills(
        self,
        candidate: Dict
    ) -> List[Dict]:

        return candidate.get(
            "skills",
            []
        )

    def get_education(
        self,
        candidate: Dict
    ) -> List[Dict]:

        return candidate.get(
            "education",
            []
        )

    def get_signals(
        self,
        candidate: Dict
    ) -> Dict:

        return candidate.get(
            "redrob_signals",
            {}
        )

    # =====================================================
    # TEXT CREATION
    # =====================================================

    def build_candidate_text(
        self,
        candidate: Dict
    ) -> str:

        """
        Creates a single text blob
        for semantic embedding.
        """

        profile = self.get_profile(
            candidate
        )

        text_parts = []

        # -----------------------------
        # Headline
        # -----------------------------

        text_parts.append(
            profile.get(
                "headline",
                ""
            )
        )

        # -----------------------------
        # Summary
        # -----------------------------

        text_parts.append(
            profile.get(
                "summary",
                ""
            )
        )

        # -----------------------------
        # Current Title
        # -----------------------------

        text_parts.append(
            profile.get(
                "current_title",
                ""
            )
        )

        # -----------------------------
        # Skills
        # -----------------------------

        skills = self.get_skills(
            candidate
        )

        skill_names = []

        for skill in skills:

            name = skill.get(
                "name",
                ""
            )

            proficiency = skill.get(
                "proficiency",
                ""
            )

            skill_names.append(
                f"{name} {proficiency}"
            )

        text_parts.append(
            " ".join(skill_names)
        )

        # -----------------------------
        # Career History
        # -----------------------------

        for role in self.get_career_history(
            candidate
        ):

            text_parts.append(
                role.get(
                    "title",
                    ""
                )
            )

            text_parts.append(
                role.get(
                    "description",
                    ""
                )
            )

        # -----------------------------
        # Education
        # -----------------------------

        for edu in self.get_education(
            candidate
        ):

            text_parts.append(
                edu.get(
                    "field_of_study",
                    ""
                )
            )

            text_parts.append(
                edu.get(
                    "degree",
                    ""
                )
            )

        return " ".join(
            str(x)
            for x in text_parts
            if x
        )

    # =====================================================
    # CANDIDATE SUMMARY
    # =====================================================

    def get_candidate_summary(
        self,
        candidate: Dict
    ) -> Dict:

        profile = self.get_profile(
            candidate
        )

        return {

            "candidate_id":
                candidate.get(
                    "candidate_id"
                ),

            "headline":
                profile.get(
                    "headline"
                ),

            "title":
                profile.get(
                    "current_title"
                ),

            "experience":
                profile.get(
                    "years_of_experience"
                ),

            "location":
                profile.get(
                    "location"
                ),

            "country":
                profile.get(
                    "country"
                )
        }