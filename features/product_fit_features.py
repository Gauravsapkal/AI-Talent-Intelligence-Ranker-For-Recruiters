"""
product_fit_features.py

Product / Startup Fit Scoring Engine

Purpose
-------
The Redrob JD strongly prefers engineers who:

✓ Ship products
✓ Work with real users
✓ Build production systems
✓ Run experiments
✓ Improve metrics
✓ Think beyond code

The JD explicitly says:
"slightly more shipper than researcher"

This file detects those signals.

Output:
--------
Product Fit Score (0 - 100)
"""

from config import PRODUCT_KEYWORDS


class ProductFitFeatureExtractor:

    def __init__(self):

        self.shipment_keywords = [

            "shipped",
            "launched",
            "released",
            "production",
            "deployment",
            "go live",
            "rollout",
            "feature release"
        ]

        self.user_keywords = [

            "users",
            "customers",
            "user adoption",
            "user engagement",
            "customer retention",
            "customer feedback",
            "recruiters"
        ]

        self.scale_keywords = [

            "scale",
            "latency",
            "throughput",
            "distributed",
            "real-time",
            "high availability",
            "optimization",
            "performance"
        ]

        self.experiment_keywords = [

            "ab testing",
            "a/b testing",
            "experimentation",
            "evaluation",
            "benchmark",
            "metrics",
            "kpi"
        ]

        self.ownership_keywords = [

            "owned",
            "led",
            "responsible for",
            "architected",
            "designed",
            "delivered",
            "built end-to-end"
        ]

        self.startup_keywords = [

            "startup",
            "early stage",
            "founding engineer",
            "seed",
            "series a",
            "series b",
            "0 to 1",
            "greenfield"
        ]

    # =====================================================
    # MAIN METHOD
    # =====================================================

    def compute_score(
        self,
        candidate
    ):

        score = 0

        text = self._build_text(
            candidate
        )

        score += self._shipment_score(
            text
        )

        score += self._user_focus_score(
            text
        )

        score += self._scale_score(
            text
        )

        score += self._experiment_score(
            text
        )

        score += self._ownership_score(
            text
        )

        score += self._startup_score(
            text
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
    # SHIPPED PRODUCTS
    # =====================================================

    def _shipment_score(
        self,
        text
    ):

        score = 0

        for keyword in self.shipment_keywords:

            if keyword in text:

                score += 5

        return min(
            score,
            20
        )

    # =====================================================
    # USER IMPACT
    # =====================================================

    def _user_focus_score(
        self,
        text
    ):

        score = 0

        for keyword in self.user_keywords:

            if keyword in text:

                score += 4

        return min(
            score,
            15
        )

    # =====================================================
    # SCALE SYSTEMS
    # =====================================================

    def _scale_score(
        self,
        text
    ):

        score = 0

        for keyword in self.scale_keywords:

            if keyword in text:

                score += 4

        return min(
            score,
            15
        )

    # =====================================================
    # EXPERIMENTATION
    # =====================================================

    def _experiment_score(
        self,
        text
    ):

        score = 0

        for keyword in self.experiment_keywords:

            if keyword in text:

                score += 4

        return min(
            score,
            15
        )

    # =====================================================
    # OWNERSHIP
    # =====================================================

    def _ownership_score(
        self,
        text
    ):

        score = 0

        for keyword in self.ownership_keywords:

            if keyword in text:

                score += 4

        return min(
            score,
            15
        )

    # =====================================================
    # STARTUP FIT
    # =====================================================

    def _startup_score(
        self,
        text
    ):

        score = 0

        for keyword in self.startup_keywords:

            if keyword in text:

                score += 5

        return min(
            score,
            20
        )

    # =====================================================
    # BUILD TEXT
    # =====================================================

    def _build_text(
        self,
        candidate
    ):

        profile = candidate.get(
            "profile",
            {}
        )

        parts = []

        parts.append(
            profile.get(
                "headline",
                ""
            )
        )

        parts.append(
            profile.get(
                "summary",
                ""
            )
        )

        for role in candidate.get(
            "career_history",
            []
        ):

            parts.append(
                role.get(
                    "title",
                    ""
                )
            )

            parts.append(
                role.get(
                    "description",
                    ""
                )
            )

        return " ".join(
            str(x).lower()
            for x in parts
            if x
        )

    # =====================================================
    # DEBUG
    # =====================================================

    def explain_product_fit(
        self,
        candidate
    ):

        text = self._build_text(
            candidate
        )

        matches = []

        all_keywords = (
            self.shipment_keywords
            + self.user_keywords
            + self.scale_keywords
            + self.experiment_keywords
            + self.ownership_keywords
            + self.startup_keywords
        )

        for keyword in all_keywords:

            if keyword in text:

                matches.append(
                    keyword
                )

        return {

            "candidate_id":
                candidate.get(
                    "candidate_id"
                ),

            "product_fit_score":
                self.compute_score(
                    candidate
                ),

            "matched_signals":
                matches[:20]
        }