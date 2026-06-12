"""
main.py

Development Version
Uses only first 100 candidates for testing.
"""

import pandas as pd
from tqdm import tqdm

from config import (
    CANDIDATES_FILE,
    JOB_DESCRIPTION_FILE,
    OUTPUT_FILE,
    TOP_K
)

from parser.candidate_parser import CandidateParser
from parser.jd_parser import JDParser

from features.semantic_features import SemanticFeatureExtractor
from features.skill_features import SkillFeatureExtractor
from features.career_features import CareerFeatureExtractor
from features.behavior_features import BehaviorFeatureExtractor
from features.product_fit_features import ProductFitFeatureExtractor
from features.trust_features import TrustFeatureExtractor
from features.risk_features import RiskFeatureExtractor

from scoring.scorer import CandidateScorer
from reasoning.reasoning_generator import ReasoningGenerator


def main():

    print("=" * 60)
    print("REDROB AI TALENT INTELLIGENCE RANKER")
    print("=" * 60)

    # ==================================================
    # LOAD JD
    # ==================================================

    print("\n[1/7] Loading Job Description...")

    jd_parser = JDParser()

    job_description = jd_parser.load_job_description(
        JOB_DESCRIPTION_FILE
    )

    print("✓ Job Description Loaded")

    # ==================================================
    # LOAD CANDIDATES
    # ==================================================

    print("\n[2/7] Loading Candidates...")

    candidate_parser = CandidateParser()

    candidates = candidate_parser.load_candidates(
        CANDIDATES_FILE
    )

    print(
        f"✓ Original Dataset Size: {len(candidates)}"
    )

    # ==================================================
    # DEVELOPMENT MODE For !00 candidates
    # ==================================================

   # candidates = candidates[:100]

   # print("✓ Development Mode Active")
   # print(
    #    f"✓ Using {len(candidates)} candidates"
   # )

    # ==================================================
    # INITIALIZE COMPONENTS
    # ==================================================

    print("\n[3/7] Initializing Components...")

    semantic_extractor = (
        SemanticFeatureExtractor()
    )

    skill_extractor = (
        SkillFeatureExtractor()
    )

    career_extractor = (
        CareerFeatureExtractor()
    )

    behavior_extractor = (
        BehaviorFeatureExtractor()
    )

    product_extractor = (
        ProductFitFeatureExtractor()
    )

    trust_extractor = (
        TrustFeatureExtractor()
    )

    risk_extractor = (
        RiskFeatureExtractor()
    )

    scorer = CandidateScorer()

    reasoning_generator = (
        ReasoningGenerator()
    )

    print("✓ Components Initialized")

    # ==================================================
    # SCORE CANDIDATES
    # ==================================================

    print("\n[4/7] Computing Scores...")

    ranked_candidates = []

    for candidate in tqdm(
        candidates,
        desc="Scoring Candidates"
    ):

        try:

            semantic_score = (
                semantic_extractor.compute_score(
                    job_description,
                    candidate
                )
            )

            skill_score = (
                skill_extractor.compute_score(
                    job_description,
                    candidate
                )
            )

            career_score = (
                career_extractor.compute_score(
                    candidate
                )
            )

            behavior_score = (
                behavior_extractor.compute_score(
                    candidate
                )
            )

            product_score = (
                product_extractor.compute_score(
                    candidate
                )
            )

            trust_score = (
                trust_extractor.compute_score(
                    candidate
                )
            )

            risk_penalty = (
                risk_extractor.compute_penalty(
                    candidate
                )
            )

            final_score = (
                scorer.calculate_score(
                    semantic_score=semantic_score,
                    skill_score=skill_score,
                    career_score=career_score,
                    behavior_score=behavior_score,
                    product_score=product_score,
                    trust_score=trust_score,
                    risk_penalty=risk_penalty
                )
            )

            ranked_candidates.append({

                "candidate":
                    candidate,

                "score":
                    final_score,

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
                    risk_penalty
            })

        except Exception as e:

            print(
                f"Error processing "
                f"{candidate.get('candidate_id')} : "
                f"{e}"
            )

    print("✓ Candidate Scoring Complete")

    # ==================================================
    # SORT
    # ==================================================

    print("\n[5/7] Ranking Candidates...")

    ranked_candidates = sorted(
        ranked_candidates,
        key=lambda x: x["score"],
        reverse=True
    )

    top_candidates = ranked_candidates[:TOP_K]

    print(
        f"✓ Top {len(top_candidates)} Candidates Selected"
    )

    # ==================================================
    # REASONING
    # ==================================================

    print("\n[6/7] Generating Reasoning...")

    submission_rows = []

    for rank, item in enumerate(
        top_candidates,
        start=1
    ):

        candidate = item["candidate"]

        reasoning = (
            reasoning_generator.generate_reasoning(
                candidate=candidate,
                score=item["score"],
                semantic_score=item["semantic_score"],
                skill_score=item["skill_score"],
                career_score=item["career_score"],
                behavior_score=item["behavior_score"]
            )
        )

        submission_rows.append({

            "candidate_id":
                candidate["candidate_id"],

            "rank":
                rank,

            "score":
                round(
                    item["score"],
                    6
                ),

            "reasoning":
                reasoning
        })

    print("✓ Reasoning Generated")

    # ==================================================
    # EXPORT
    # ==================================================

    print("\n[7/7] Exporting Submission...")

    submission_df = pd.DataFrame(
        submission_rows
    )

    submission_df.to_csv(
        OUTPUT_FILE,
        index=False
    )

    print(
        f"\n✓ Submission saved to:\n"
        f"{OUTPUT_FILE}"
    )

    print(
        f"\nTotal Rows: "
        f"{len(submission_df)}"
    )

    print("\nDONE!")


if __name__ == "__main__":
    main()