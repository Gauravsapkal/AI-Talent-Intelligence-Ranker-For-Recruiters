"""
risk_features.py

Risk Detection & Penalty Engine

Purpose
-------
Detect candidates that appear strong
on paper but violate important
requirements from the JD.

The Redrob challenge explicitly warns
about:
- Honeypots
- Keyword Stuffers
- Inactive Candidates
- Research-only Profiles
- Non-coding Managers

Output
------
Penalty Score (0 - 100)

Higher penalty = worse candidate
"""

from datetime import datetime


class RiskFeatureExtractor:

    def __init__(self):

        self.manager_keywords = [

            "manager",
            "director",
            "vp",
            "vice president",
            "head",
            "chief"
        ]

        self.research_keywords = [

            "research",
            "research assistant",
            "research fellow",
            "academic",
            "laboratory",
            "publication",
            "paper",
            "thesis",
            "phd research"
        ]

        self.langchain_keywords = [

            "langchain",
            "prompt engineering",
            "chatgpt",
            "openai api"
        ]

        self.production_keywords = [

            "production",
            "deployment",
            "deployed",
            "users",
            "customer",
            "latency",
            "scale",
            "monitoring",
            "pipeline",
            "real-time"
        ]

    # =====================================================
    # MAIN METHOD
    # =====================================================

    def compute_penalty(
        self,
        candidate
    ):

        penalty = 0

        penalty += self._manager_penalty(
            candidate
        )

        penalty += self._github_penalty(
            candidate
        )

        penalty += self._inactive_penalty(
            candidate
        )

        penalty += self._notice_period_penalty(
            candidate
        )

        penalty += self._research_penalty(
            candidate
        )

        penalty += self._langchain_only_penalty(
            candidate
        )

        penalty += self._low_response_penalty(
            candidate
        )

        return round(
            min(penalty, 100),
            2
        )

    # =====================================================
    # MANAGER PENALTY
    # =====================================================

    def _manager_penalty(
        self,
        candidate
    ):

        profile = candidate.get(
            "profile",
            {}
        )

        title = profile.get(
            "current_title",
            ""
        ).lower()

        for keyword in self.manager_keywords:

            if keyword in title:

                return 15

        return 0

    # =====================================================
    # NO GITHUB PENALTY
    # =====================================================

    def _github_penalty(
        self,
        candidate
    ):

        signals = candidate.get(
            "redrob_signals",
            {}
        )

        github_score = signals.get(
            "github_activity_score",
            -1
        )

        if github_score == -1:

            return 10

        return 0

    # =====================================================
    # INACTIVE USER
    # =====================================================

    def _inactive_penalty(
        self,
        candidate
    ):

        signals = candidate.get(
            "redrob_signals",
            {}
        )

        last_active = signals.get(
            "last_active_date"
        )

        if not last_active:

            return 5

        try:

            active_date = datetime.strptime(
                last_active,
                "%Y-%m-%d"
            )

            days = (
                datetime.now() -
                active_date
            ).days

            if days > 180:

                return 20

            elif days > 120:

                return 15

            elif days > 90:

                return 10

            return 0

        except Exception:

            return 5

    # =====================================================
    # NOTICE PERIOD
    # =====================================================

    def _notice_period_penalty(
        self,
        candidate
    ):

        signals = candidate.get(
            "redrob_signals",
            {}
        )

        notice = signals.get(
            "notice_period_days",
            0
        )

        if notice > 150:

            return 15

        if notice > 120:

            return 10

        if notice > 90:

            return 5

        return 0

    # =====================================================
    # RESEARCH ONLY
    # =====================================================

    def _research_penalty(
        self,
        candidate
    ):

        profile = candidate.get(
            "profile",
            {}
        )

        text = profile.get(
            "summary",
            ""
        ).lower()

        history = candidate.get(
            "career_history",
            []
        )

        for role in history:

            text += " "

            text += role.get(
                "description",
                ""
            ).lower()

        research_hits = 0

        for keyword in self.research_keywords:

            if keyword in text:

                research_hits += 1

        production_hits = 0

        for keyword in self.production_keywords:

            if keyword in text:

                production_hits += 1

        # Research heavy but no production

        if (
            research_hits >= 3
            and production_hits <= 1
        ):

            return 20

        return 0

    # =====================================================
    # LANGCHAIN ONLY AI
    # =====================================================

    def _langchain_only_penalty(
        self,
        candidate
    ):

        profile = candidate.get(
            "profile",
            {}
        )

        text = profile.get(
            "summary",
            ""
        ).lower()

        history = candidate.get(
            "career_history",
            []
        )

        for role in history:

            text += " "

            text += role.get(
                "description",
                ""
            ).lower()

        langchain_hits = 0

        for keyword in self.langchain_keywords:

            if keyword in text:

                langchain_hits += 1

        strong_ml_keywords = [

            "retrieval",
            "ranking",
            "embeddings",
            "vector database",
            "machine learning",
            "deep learning",
            "nlp",
            "training"
        ]

        ml_hits = 0

        for keyword in strong_ml_keywords:

            if keyword in text:

                ml_hits += 1

        if (
            langchain_hits >= 2
            and ml_hits <= 2
        ):

            return 15

        return 0

    # =====================================================
    # LOW RESPONSE RATE
    # =====================================================

    def _low_response_penalty(
        self,
        candidate
    ):

        signals = candidate.get(
            "redrob_signals",
            {}
        )

        response_rate = signals.get(
            "recruiter_response_rate",
            0
        )

        if response_rate < 0.10:

            return 10

        if response_rate < 0.20:

            return 5

        return 0

    # =====================================================
    # DEBUG
    # =====================================================

    def explain_penalties(
        self,
        candidate
    ):

        return {

            "candidate_id":
                candidate.get(
                    "candidate_id"
                ),

            "total_penalty":
                self.compute_penalty(
                    candidate
                ),

            "manager_penalty":
                self._manager_penalty(
                    candidate
                ),

            "github_penalty":
                self._github_penalty(
                    candidate
                ),

            "inactive_penalty":
                self._inactive_penalty(
                    candidate
                ),

            "notice_penalty":
                self._notice_period_penalty(
                    candidate
                ),

            "research_penalty":
                self._research_penalty(
                    candidate
                ),

            "langchain_penalty":
                self._langchain_only_penalty(
                    candidate
                )
        }