"""
behavior_features.py

Behavioral Signal Scoring Engine

Purpose
-------
Evaluate candidate quality using
Redrob behavioral signals.

These signals are extremely important
because the challenge documentation
explicitly states that behavior often
predicts hiring success better than
profile data alone.

Output
------
Behavior Score: 0 - 100
"""

from datetime import datetime

from config import (
    GOOD_RESPONSE_RATE,
    GOOD_INTERVIEW_RATE,
    GOOD_GITHUB_SCORE,
    GOOD_PROFILE_COMPLETENESS
)


class BehaviorFeatureExtractor:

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

        score = 0

        score += self._profile_completeness(
            signals
        )

        score += self._response_rate_score(
            signals
        )

        score += self._github_score(
            signals
        )

        score += self._interview_score(
            signals
        )

        score += self._offer_score(
            signals
        )

        score += self._activity_score(
            signals
        )

        score += self._recruiter_interest_score(
            signals
        )

        score += self._verification_score(
            signals
        )

        score = min(
            score,
            100
        )

        return round(
            score,
            2
        )

    # =====================================================
    # PROFILE COMPLETENESS
    # =====================================================

    def _profile_completeness(
        self,
        signals
    ):

        value = signals.get(
            "profile_completeness_score",
            0
        )

        if value >= 90:
            return 15

        if value >= 80:
            return 12

        if value >= 70:
            return 8

        if value >= 50:
            return 4

        return 0

    # =====================================================
    # RECRUITER RESPONSE RATE
    # =====================================================

    def _response_rate_score(
        self,
        signals
    ):

        rate = signals.get(
            "recruiter_response_rate",
            0
        )

        if rate >= 0.80:
            return 15

        if rate >= 0.60:
            return 12

        if rate >= 0.40:
            return 8

        if rate >= 0.20:
            return 4

        return 0

    # =====================================================
    # GITHUB ACTIVITY
    # =====================================================

    def _github_score(
        self,
        signals
    ):

        github = signals.get(
            "github_activity_score",
            -1
        )

        if github == -1:
            return 0

        if github >= 80:
            return 15

        if github >= 60:
            return 12

        if github >= 40:
            return 8

        if github >= 20:
            return 4

        return 1

    # =====================================================
    # INTERVIEW COMPLETION
    # =====================================================

    def _interview_score(
        self,
        signals
    ):

        rate = signals.get(
            "interview_completion_rate",
            0
        )

        if rate >= 0.90:
            return 12

        if rate >= 0.75:
            return 10

        if rate >= 0.60:
            return 6

        if rate >= 0.40:
            return 3

        return 0

    # =====================================================
    # OFFER ACCEPTANCE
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
            return 0

        if rate >= 0.90:
            return 10

        if rate >= 0.75:
            return 8

        if rate >= 0.50:
            return 5

        return 2

    # =====================================================
    # RECENT ACTIVITY
    # =====================================================

    def _activity_score(
        self,
        signals
    ):

        last_active = signals.get(
            "last_active_date"
        )

        if not last_active:
            return 0

        try:

            active_date = datetime.strptime(
                last_active,
                "%Y-%m-%d"
            )

            today = datetime.now()

            days = (
                today - active_date
            ).days

            if days <= 7:
                return 10

            if days <= 30:
                return 8

            if days <= 60:
                return 5

            if days <= 90:
                return 2

            return 0

        except Exception:

            return 0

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

        searches = signals.get(
            "search_appearance_30d",
            0
        )

        score = 0

        if saved >= 20:
            score += 5

        elif saved >= 10:
            score += 3

        elif saved >= 5:
            score += 2

        if searches >= 500:
            score += 5

        elif searches >= 200:
            score += 3

        elif searches >= 100:
            score += 2

        return score

    # =====================================================
    # VERIFIED PROFILE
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
            score += 2

        if signals.get(
            "verified_phone",
            False
        ):
            score += 2

        if signals.get(
            "linkedin_connected",
            False
        ):
            score += 2

        return score

    # =====================================================
    # OPEN TO WORK
    # =====================================================

    def is_open_to_work(
        self,
        candidate
    ):

        signals = candidate.get(
            "redrob_signals",
            {}
        )

        return signals.get(
            "open_to_work_flag",
            False
        )

    # =====================================================
    # RELOCATION
    # =====================================================

    def willing_to_relocate(
        self,
        candidate
    ):

        signals = candidate.get(
            "redrob_signals",
            {}
        )

        return signals.get(
            "willing_to_relocate",
            False
        )

    # =====================================================
    # DEBUG METHOD
    # =====================================================

    def explain_behavior_score(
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

            "behavior_score":
                self.compute_score(
                    candidate
                ),

            "response_rate":
                signals.get(
                    "recruiter_response_rate"
                ),

            "github":
                signals.get(
                    "github_activity_score"
                ),

            "interview_rate":
                signals.get(
                    "interview_completion_rate"
                ),

            "open_to_work":
                signals.get(
                    "open_to_work_flag"
                )
        }