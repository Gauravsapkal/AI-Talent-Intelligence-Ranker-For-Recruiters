"""
reasoning_generator.py

Recruiter Grade Reasoning Generator

Purpose
-------
Generate transparent explanations
for why a candidate was ranked.

Uses:
- Skills
- Experience
- GitHub Activity
- Interview Performance
- Recruiter Signals
- Trust Signals

Output:
Human-readable explanation
"""


class ReasoningGenerator:

    def __init__(self):
        pass

    # =====================================================
    # MAIN METHOD
    # =====================================================

    def generate_reasoning(
        self,
        candidate,
        score,
        semantic_score,
        skill_score,
        career_score,
        behavior_score
    ):

        profile = candidate.get(
            "profile",
            {}
        )

        signals = candidate.get(
            "redrob_signals",
            {}
        )

        title = profile.get(
            "current_title",
            "Unknown"
        )

        years = profile.get(
            "years_of_experience",
            0
        )

        skills = self._extract_top_skills(
            candidate
        )

        github = signals.get(
            "github_activity_score",
            -1
        )

        response_rate = int(

            signals.get(
                "recruiter_response_rate",
                0
            ) * 100
        )

        interview_rate = int(

            signals.get(
                "interview_completion_rate",
                0
            ) * 100
        )

        trust_signals = []

        if signals.get(
            "verified_email",
            False
        ):
            trust_signals.append(
                "Verified Email"
            )

        if signals.get(
            "verified_phone",
            False
        ):
            trust_signals.append(
                "Verified Phone"
            )

        if signals.get(
            "linkedin_connected",
            False
        ):
            trust_signals.append(
                "LinkedIn Connected"
            )

        reasoning = []

        # =================================================
        # EXPERIENCE
        # =================================================

        reasoning.append(

            f"{years} years of experience as "
            f"{title}"
        )

        # =================================================
        # SKILLS
        # =================================================

        if skills:

            reasoning.append(

                "Key skills: "
                + ", ".join(
                    skills[:5]
                )
            )

        # =================================================
        # STRONG FEATURES
        # =================================================

        if semantic_score >= 70:

            reasoning.append(
                "Strong semantic alignment with job requirements"
            )

        if skill_score >= 70:

            reasoning.append(
                "Strong technical skill match"
            )

        if career_score >= 70:

            reasoning.append(
                "Relevant career progression and role alignment"
            )

        if behavior_score >= 70:

            reasoning.append(
                "Strong behavioral and platform engagement signals"
            )

        # =================================================
        # GITHUB
        # =================================================

        if github >= 70:

            reasoning.append(

                f"High GitHub activity ({github:.0f})"
            )

        elif github >= 40:

            reasoning.append(

                f"Active GitHub profile ({github:.0f})"
            )

        # =================================================
        # INTERVIEW SIGNALS
        # =================================================

        if interview_rate >= 80:

            reasoning.append(

                f"Excellent interview completion rate ({interview_rate}%)"
            )

        elif interview_rate >= 60:

            reasoning.append(

                f"Good interview completion rate ({interview_rate}%)"
            )

        # =================================================
        # RECRUITER RESPONSE
        # =================================================

        if response_rate >= 70:

            reasoning.append(

                f"Strong recruiter responsiveness ({response_rate}%)"
            )

        elif response_rate >= 50:

            reasoning.append(

                f"Good recruiter responsiveness ({response_rate}%)"
            )

        # =================================================
        # TRUST SIGNALS
        # =================================================

        if trust_signals:

            reasoning.append(

                "Trust signals: "
                + ", ".join(
                    trust_signals
                )
            )

        # =================================================
        # FINAL SUMMARY
        # =================================================

        final_reasoning = ". ".join(
            reasoning
        )

        return final_reasoning + "."

    # =====================================================
    # TOP SKILLS
    # =====================================================

    def _extract_top_skills(
        self,
        candidate
    ):

        skills = []

        for skill in candidate.get(
            "skills",
            []
        ):

            name = skill.get(
                "name",
                ""
            )

            endorsements = skill.get(
                "endorsements",
                0
            )

            skills.append(

                (
                    name,
                    endorsements
                )
            )

        skills.sort(

            key=lambda x: x[1],

            reverse=True
        )

        return [

            skill[0]

            for skill in skills[:10]
        ]

    # =====================================================
    # SUMMARY
    # =====================================================

    def generate_summary(
        self,
        candidate
    ):

        profile = candidate.get(
            "profile",
            {}
        )

        return {

            "candidate_id":
                candidate.get(
                    "candidate_id"
                ),

            "title":
                profile.get(
                    "current_title"
                ),

            "experience":
                profile.get(
                    "years_of_experience"
                ),

            "top_skills":
                self._extract_top_skills(
                    candidate
                )[:5]
        }

    # =====================================================
    # DEBUG
    # =====================================================

    def explain(
        self,
        candidate
    ):

        summary = self.generate_summary(
            candidate
        )

        return {

            "candidate_id":
                summary[
                    "candidate_id"
                ],

            "title":
                summary[
                    "title"
                ],

            "experience":
                summary[
                    "experience"
                ],

            "top_skills":
                summary[
                    "top_skills"
                ]
        }