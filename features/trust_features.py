"""
trust_features.py

Candidate Trust & Reliability Engine

Purpose
-------
Measures how trustworthy and recruiter-ready
a candidate is using platform signals.

Uses:

1. Verification Signals
2. Profile Completeness
3. Skill Assessments
4. Recruiter Interest
5. Activity Signals
6. Offer History

Output:
0-100
"""


class TrustFeatureExtractor:

    def __init__(self):
        pass

    # =====================================================
    # MAIN METHOD
    # =====================================================

    def compute_score(
        self,
        candidate
    ):

        signals = candidate.get(
            "redrob_signals",
            {}
        )

        verification = (
            self._verification_score(
                signals
            )
        )

        profile_score = (
            self._profile_score(
                signals
            )
        )

        assessment_score = (
            self._assessment_score(
                signals
            )
        )

        recruiter_score = (
            self._recruiter_interest_score(
                signals
            )
        )

        offer_score = (
            self._offer_score(
                signals
            )
        )

        final_score = (

            verification * 0.20 +

            profile_score * 0.25 +

            assessment_score * 0.30 +

            recruiter_score * 0.15 +

            offer_score * 0.10
        )

        return round(
            min(final_score, 100),
            2
        )

    # =====================================================
    # VERIFICATION
    # =====================================================

    def _verification_score(
        self,
        signals
    ):

        score = 0

        if signals.get(
            "verified_email",
            False
        ):
            score += 35

        if signals.get(
            "verified_phone",
            False
        ):
            score += 35

        if signals.get(
            "linkedin_connected",
            False
        ):
            score += 30

        return score

    # =====================================================
    # PROFILE COMPLETENESS
    # =====================================================

    def _profile_score(
        self,
        signals
    ):

        completeness = signals.get(
            "profile_completeness_score",
            0
        )

        return min(
            completeness,
            100
        )

    # =====================================================
    # ASSESSMENTS
    # =====================================================

    def _assessment_score(
        self,
        signals
    ):

        assessments = signals.get(
            "skill_assessment_scores",
            {}
        )

        if not assessments:
            return 0

        values = list(
            assessments.values()
        )

        return sum(values) / len(values)

    # =====================================================
    # RECRUITER INTEREST
    # =====================================================

    def _recruiter_interest_score(
        self,
        signals
    ):

        saved = signals.get(
            "saved_by_recruiters_30d",
            0
        )

        appearances = signals.get(
            "search_appearance_30d",
            0
        )

        score = 0

        if saved >= 20:
            score += 50

        elif saved >= 10:
            score += 35

        elif saved >= 5:
            score += 20

        if appearances >= 500:
            score += 50

        elif appearances >= 250:
            score += 35

        elif appearances >= 100:
            score += 20

        return min(score, 100)

    # =====================================================
    # OFFER HISTORY
    # =====================================================

    def _offer_score(
        self,
        signals
    ):

        rate = signals.get(
            "offer_acceptance_rate",
            -1
        )

        if rate == -1:
            return 50

        return rate * 100

    # =====================================================
    # DEBUG
    # =====================================================

    def explain_trust_score(
        self,
        candidate
    ):

        signals = candidate.get(
            "redrob_signals",
            {}
        )

        return {

            "candidate_id":
                candidate.get(
                    "candidate_id"
                ),

            "trust_score":
                self.compute_score(
                    candidate
                ),

            "verified_email":
                signals.get(
                    "verified_email"
                ),

            "verified_phone":
                signals.get(
                    "verified_phone"
                ),

            "linkedin_connected":
                signals.get(
                    "linkedin_connected"
                ),

            "profile_completeness":
                signals.get(
                    "profile_completeness_score"
                )
        }