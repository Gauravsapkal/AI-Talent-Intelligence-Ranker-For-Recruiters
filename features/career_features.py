"""
career_features.py

Advanced Career Intelligence Engine

Measures:

1. Role Alignment
2. Career Growth
3. Leadership
4. Industry Alignment
5. Stability
6. Production Impact
7. Company Progression

Output:
0-100
"""

from config import TARGET_TITLES


class CareerFeatureExtractor:

    def __init__(self):

        self.target_titles = [

            "ai engineer",
            "machine learning engineer",
            "ml engineer",
            "nlp engineer",
            "applied scientist",
            "data scientist",
            "research engineer",
            "search engineer",
            "ranking engineer",
            "recommendation engineer",
            "software engineer",
            "backend engineer",
            "data engineer"
        ]

        self.target_industries = [

            "artificial intelligence",
            "machine learning",
            "software",
            "technology",
            "data",
            "internet",
            "search",
            "cloud",
            "saas"
        ]

        self.leadership_keywords = [

            "led",
            "managed",
            "mentored",
            "owner",
            "owned",
            "architected",
            "responsible for",
            "hired",
            "built team"
        ]

        self.production_keywords = [

            "production",
            "deployment",
            "deployed",
            "real-time",
            "latency",
            "scale",
            "distributed",
            "monitoring",
            "pipeline",
            "users",
            "customers"
        ]

    # =====================================================
    # MAIN
    # =====================================================

    def compute_score(
        self,
        candidate
    ):

        role_score = (
            self._role_alignment_score(
                candidate
            )
        )

        growth_score = (
            self._career_growth_score(
                candidate
            )
        )

        leadership_score = (
            self._leadership_score(
                candidate
            )
        )

        industry_score = (
            self._industry_score(
                candidate
            )
        )

        stability_score = (
            self._stability_score(
                candidate
            )
        )

        production_score = (
            self._production_score(
                candidate
            )
        )

        company_progression = (
            self._company_progression_score(
                candidate
            )
        )

        final_score = (

            role_score * 0.25 +

            growth_score * 0.20 +

            leadership_score * 0.10 +

            industry_score * 0.10 +

            stability_score * 0.10 +

            production_score * 0.15 +

            company_progression * 0.10
        )

        return round(
            min(final_score, 100),
            2
        )

    # =====================================================
    # ROLE ALIGNMENT
    # =====================================================

    def _role_alignment_score(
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

        score = 0

        for target in self.target_titles:

            if target in title:

                score += 20

        history = candidate.get(
            "career_history",
            []
        )

        for role in history:

            role_title = role.get(
                "title",
                ""
            ).lower()

            for target in self.target_titles:

                if target in role_title:

                    score += 5

        return min(score, 100)

    # =====================================================
    # CAREER GROWTH
    # =====================================================

    def _career_growth_score(
        self,
        candidate
    ):

        history = candidate.get(
            "career_history",
            []
        )

        if len(history) <= 1:
            return 50

        seniority_words = {

            "intern": 1,
            "junior": 2,
            "engineer": 3,
            "senior": 4,
            "lead": 5,
            "staff": 6,
            "principal": 7
        }

        levels = []

        for role in history:

            title = role.get(
                "title",
                ""
            ).lower()

            level = 0

            for word, value in (
                seniority_words.items()
            ):

                if word in title:

                    level = max(
                        level,
                        value
                    )

            levels.append(level)

        if len(levels) < 2:
            return 50

        growth = max(levels) - min(levels)

        if growth >= 4:
            return 100

        if growth >= 3:
            return 80

        if growth >= 2:
            return 60

        if growth >= 1:
            return 40

        return 20

    # =====================================================
    # LEADERSHIP
    # =====================================================

    def _leadership_score(
        self,
        candidate
    ):

        text = ""

        for role in candidate.get(
            "career_history",
            []
        ):

            text += " "

            text += role.get(
                "description",
                ""
            ).lower()

        hits = 0

        for keyword in self.leadership_keywords:

            if keyword in text:

                hits += 1

        return min(
            hits * 20,
            100
        )

    # =====================================================
    # INDUSTRY ALIGNMENT
    # =====================================================

    def _industry_score(
        self,
        candidate
    ):

        history = candidate.get(
            "career_history",
            []
        )

        hits = 0

        for role in history:

            industry = role.get(
                "industry",
                ""
            ).lower()

            for target in self.target_industries:

                if target in industry:

                    hits += 1

        return min(
            hits * 20,
            100
        )

    # =====================================================
    # STABILITY
    # =====================================================

    def _stability_score(
        self,
        candidate
    ):

        history = candidate.get(
            "career_history",
            []
        )

        if not history:
            return 0

        total_months = 0

        for role in history:

            total_months += role.get(
                "duration_months",
                0
            )

        avg_duration = (
            total_months
            / len(history)
        )

        if avg_duration >= 36:
            return 100

        if avg_duration >= 24:
            return 80

        if avg_duration >= 18:
            return 60

        if avg_duration >= 12:
            return 40

        return 20

    # =====================================================
    # PRODUCTION IMPACT
    # =====================================================

    def _production_score(
        self,
        candidate
    ):

        text = ""

        for role in candidate.get(
            "career_history",
            []
        ):

            text += " "

            text += role.get(
                "description",
                ""
            ).lower()

        hits = 0

        for keyword in self.production_keywords:

            if keyword in text:

                hits += 1

        return min(
            hits * 15,
            100
        )

    # =====================================================
    # COMPANY PROGRESSION
    # =====================================================

    def _company_progression_score(
        self,
        candidate
    ):

        company_sizes = {

            "1-10": 1,
            "11-50": 2,
            "51-200": 3,
            "201-500": 4,
            "501-1000": 5,
            "1001-5000": 6,
            "5001-10000": 7,
            "10001+": 8
        }

        history = candidate.get(
            "career_history",
            []
        )

        values = []

        for role in history:

            size = role.get(
                "company_size",
                ""
            )

            if size in company_sizes:

                values.append(
                    company_sizes[size]
                )

        if len(values) < 2:
            return 50

        growth = (
            max(values)
            - min(values)
        )

        if growth >= 4:
            return 100

        if growth >= 3:
            return 80

        if growth >= 2:
            return 60

        if growth >= 1:
            return 40

        return 20

    # =====================================================
    # DEBUG
    # =====================================================

    def explain_career_score(
        self,
        candidate
    ):

        return {

            "candidate_id":
                candidate.get(
                    "candidate_id"
                ),

            "career_score":
                self.compute_score(
                    candidate
                ),

            "role_alignment":
                self._role_alignment_score(
                    candidate
                ),

            "career_growth":
                self._career_growth_score(
                    candidate
                ),

            "leadership":
                self._leadership_score(
                    candidate
                ),

            "stability":
                self._stability_score(
                    candidate
                )
        }