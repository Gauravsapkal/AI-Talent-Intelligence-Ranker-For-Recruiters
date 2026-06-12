"""
scorer.py

Advanced Candidate Scoring Engine

Combines:

1. Semantic Match
2. Skill Match
3. Career Fit
4. Behavioral Signals
5. Product Fit
6. Trust Signals
7. Risk Penalties

Output:
Final Score (0-100)
"""

from config import (

    SEMANTIC_WEIGHT,

    SKILL_WEIGHT,

    CAREER_WEIGHT,

    BEHAVIOR_WEIGHT,

    PRODUCT_WEIGHT,

    TRUST_WEIGHT
)


class CandidateScorer:

    def __init__(self):

        self.semantic_weight = (
            SEMANTIC_WEIGHT
        )

        self.skill_weight = (
            SKILL_WEIGHT
        )

        self.career_weight = (
            CAREER_WEIGHT
        )

        self.behavior_weight = (
            BEHAVIOR_WEIGHT
        )

        self.product_weight = (
            PRODUCT_WEIGHT
        )

        self.trust_weight = (
            TRUST_WEIGHT
        )

    # =====================================================
    # MAIN SCORING METHOD
    # =====================================================

    def calculate_score(
        self,

        semantic_score,

        skill_score,

        career_score,

        behavior_score,

        product_score,

        trust_score,

        risk_penalty
    ):

        semantic_score = (
            self._normalize(
                semantic_score
            )
        )

        skill_score = (
            self._normalize(
                skill_score
            )
        )

        career_score = (
            self._normalize(
                career_score
            )
        )

        behavior_score = (
            self._normalize(
                behavior_score
            )
        )

        product_score = (
            self._normalize(
                product_score
            )
        )

        trust_score = (
            self._normalize(
                trust_score
            )
        )

        risk_penalty = (
            self._normalize(
                risk_penalty
            )
        )

        # =================================================
        # WEIGHTED SCORE
        # =================================================

        weighted_score = (

            semantic_score
            * self.semantic_weight

            +

            skill_score
            * self.skill_weight

            +

            career_score
            * self.career_weight

            +

            behavior_score
            * self.behavior_weight

            +

            product_score
            * self.product_weight

            +

            trust_score
            * self.trust_weight
        )

        # =================================================
        # PENALTY DEDUCTION
        # =================================================

        final_score = (
            weighted_score
            - risk_penalty
        )

        final_score = max(
            0,
            min(
                final_score,
                100
            )
        )

        return round(
            final_score,
            4
        )

    # =====================================================
    # NORMALIZATION
    # =====================================================

    def _normalize(
        self,
        value
    ):

        try:

            value = float(value)

        except Exception:

            return 0

        return max(
            0,
            min(
                value,
                100
            )
        )

    # =====================================================
    # SCORE BREAKDOWN
    # =====================================================

    def get_breakdown(
        self,

        semantic_score,

        skill_score,

        career_score,

        behavior_score,

        product_score,

        trust_score,

        risk_penalty
    ):

        final_score = (
            self.calculate_score(

                semantic_score,

                skill_score,

                career_score,

                behavior_score,

                product_score,

                trust_score,

                risk_penalty
            )
        )

        return {

            "semantic_score":
                semantic_score,

            "skill_score":
                skill_score,

            "career_score":
                career_score,

            "behavior_score":
                behavior_score,

            "product_score":
                product_score,

            "trust_score":
                trust_score,

            "risk_penalty":
                risk_penalty,

            "final_score":
                final_score
        }

    # =====================================================
    # DEBUG REPORT
    # =====================================================

    def debug_report(
        self,

        semantic_score,

        skill_score,

        career_score,

        behavior_score,

        product_score,

        trust_score,

        risk_penalty
    ):

        final_score = (
            self.calculate_score(

                semantic_score,

                skill_score,

                career_score,

                behavior_score,

                product_score,

                trust_score,

                risk_penalty
            )
        )

        report = f"""
======================================
FINAL SCORING REPORT
======================================

Semantic Score : {semantic_score}
Skill Score    : {skill_score}
Career Score   : {career_score}
Behavior Score : {behavior_score}
Product Score  : {product_score}
Trust Score    : {trust_score}

Risk Penalty   : {risk_penalty}

--------------------------------------
Final Score    : {final_score}
--------------------------------------
"""

        return report

    # =====================================================
    # TIE BREAKER
    # =====================================================

    def tie_break(
        self,
        candidate_a,
        candidate_b
    ):

        if (
            candidate_a["semantic_score"]
            >
            candidate_b["semantic_score"]
        ):
            return candidate_a

        if (
            candidate_b["semantic_score"]
            >
            candidate_a["semantic_score"]
        ):
            return candidate_b

        if (
            candidate_a["trust_score"]
            >
            candidate_b["trust_score"]
        ):
            return candidate_a

        if (
            candidate_b["trust_score"]
            >
            candidate_a["trust_score"]
        ):
            return candidate_b

        if (
            candidate_a["product_score"]
            >
            candidate_b["product_score"]
        ):
            return candidate_a

        if (
            candidate_b["product_score"]
            >
            candidate_a["product_score"]
        ):
            return candidate_b

        if (
            candidate_a["behavior_score"]
            >
            candidate_b["behavior_score"]
        ):
            return candidate_a

        if (
            candidate_b["behavior_score"]
            >
            candidate_a["behavior_score"]
        ):
            return candidate_b

        if (
            candidate_a["candidate"]["candidate_id"]
            <
            candidate_b["candidate"]["candidate_id"]
        ):
            return candidate_a

        return candidate_b