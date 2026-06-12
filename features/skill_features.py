"""
skill_features.py

Advanced Skill Intelligence Engine

Uses:

1. Skill Match
2. Proficiency
3. Endorsements
4. Duration
5. Assessment Scores
6. Experience Alignment

Output:
0-100
"""

from config import CORE_AI_SKILLS


class SkillFeatureExtractor:

    def __init__(self):

        self.target_skills = {

            "python": 10,
            "machine learning": 10,
            "deep learning": 8,
            "nlp": 8,

            "retrieval": 10,
            "hybrid retrieval": 8,
            "semantic search": 8,

            "ranking": 10,
            "reranking": 8,
            "re-ranking": 8,

            "embeddings": 10,

            "llm": 8,
            "large language models": 8,

            "pinecone": 5,
            "qdrant": 5,
            "weaviate": 5,
            "faiss": 5,
            "milvus": 5,

            "lora": 5,
            "qlora": 5,
            "peft": 5,

            "evaluation": 5,
            "ndcg": 5,
            "mrr": 5,
            "map": 5
        }

        self.proficiency_weights = {

            "beginner": 0.40,
            "intermediate": 0.65,
            "advanced": 0.85,
            "expert": 1.00
        }

    # =====================================================
    # MAIN METHOD
    # =====================================================

    def compute_score(
        self,
        jd_text,
        candidate
    ):

        skill_score = self._skill_match_score(
            candidate
        )

        proficiency_score = (
            self._proficiency_score(
                candidate
            )
        )

        duration_score = (
            self._duration_score(
                candidate
            )
        )

        endorsement_score = (
            self._endorsement_score(
                candidate
            )
        )

        assessment_score = (
            self._assessment_score(
                candidate
            )
        )

        experience_bonus = (
            self._experience_bonus(
                candidate
            )
        )

        final_score = (

            skill_score * 0.40 +

            proficiency_score * 0.25 +

            duration_score * 0.10 +

            endorsement_score * 0.10 +

            assessment_score * 0.10 +

            experience_bonus * 0.05
        )

        return round(
            min(final_score, 100),
            2
        )

    # =====================================================
    # SKILL MATCH SCORE
    # =====================================================

    def _skill_match_score(
        self,
        candidate
    ):

        score = 0

        skills = candidate.get(
            "skills",
            []
        )

        for skill in skills:

            name = skill.get(
                "name",
                ""
            ).lower()

            for target, value in (
                self.target_skills.items()
            ):

                if target in name:

                    score += value

        return min(score, 100)

    # =====================================================
    # PROFICIENCY SCORE
    # =====================================================

    def _proficiency_score(
        self,
        candidate
    ):

        skills = candidate.get(
            "skills",
            []
        )

        if not skills:
            return 0

        total = 0

        for skill in skills:

            proficiency = skill.get(
                "proficiency",
                "beginner"
            ).lower()

            total += (
                self.proficiency_weights.get(
                    proficiency,
                    0.4
                ) * 100
            )

        return total / len(skills)

    # =====================================================
    # DURATION SCORE
    # =====================================================

    def _duration_score(
        self,
        candidate
    ):

        skills = candidate.get(
            "skills",
            []
        )

        if not skills:
            return 0

        total_months = 0

        count = 0

        for skill in skills:

            months = skill.get(
                "duration_months",
                0
            )

            total_months += months

            count += 1

        avg_months = (
            total_months / max(count, 1)
        )

        if avg_months >= 60:
            return 100

        if avg_months >= 36:
            return 80

        if avg_months >= 24:
            return 60

        if avg_months >= 12:
            return 40

        return 20

    # =====================================================
    # ENDORSEMENT SCORE
    # =====================================================

    def _endorsement_score(
        self,
        candidate
    ):

        skills = candidate.get(
            "skills",
            []
        )

        total = 0

        count = 0

        for skill in skills:

            total += skill.get(
                "endorsements",
                0
            )

            count += 1

        avg = total / max(count, 1)

        if avg >= 50:
            return 100

        if avg >= 25:
            return 80

        if avg >= 10:
            return 60

        if avg >= 5:
            return 40

        return 20

    # =====================================================
    # ASSESSMENT SCORE
    # =====================================================

    def _assessment_score(
        self,
        candidate
    ):

        signals = candidate.get(
            "redrob_signals",
            {}
        )

        assessments = signals.get(
            "skill_assessment_scores",
            {}
        )

        if not assessments:
            return 0

        scores = list(
            assessments.values()
        )

        return (
            sum(scores)
            / len(scores)
        )

    # =====================================================
    # EXPERIENCE BONUS
    # =====================================================

    def _experience_bonus(
        self,
        candidate
    ):

        years = (

            candidate
            .get("profile", {})
            .get(
                "years_of_experience",
                0
            )
        )

        if years >= 8:
            return 100

        if years >= 5:
            return 80

        if years >= 3:
            return 60

        if years >= 1:
            return 40

        return 20

    # =====================================================
    # DEBUG
    # =====================================================

    def get_skill_report(
        self,
        candidate
    ):

        skills = []

        for skill in candidate.get(
            "skills",
            []
        ):

            skills.append({

                "name":
                    skill.get(
                        "name"
                    ),

                "proficiency":
                    skill.get(
                        "proficiency"
                    ),

                "endorsements":
                    skill.get(
                        "endorsements"
                    ),

                "duration_months":
                    skill.get(
                        "duration_months",
                        0
                    )
            })

        return {

            "candidate_id":
                candidate.get(
                    "candidate_id"
                ),

            "skill_score":
                self.compute_score(
                    "",
                    candidate
                ),

            "skills":
                skills[:15]
        }