"""
semantic_features.py

Semantic Matching Engine

Purpose:
--------
Measures how closely a candidate matches
the Job Description using embeddings.

Approach:
---------
1. Convert JD to embedding
2. Convert candidate profile to embedding
3. Calculate cosine similarity
4. Return normalized score (0-100)

Model:
------
sentence-transformers/all-MiniLM-L6-v2

This model is:
- Fast
- CPU friendly
- Suitable for 100K candidates
- Fits challenge constraints
"""

from sentence_transformers import (
    SentenceTransformer
)

from sklearn.metrics.pairwise import (
    cosine_similarity
)

import numpy as np

from config import (
    EMBEDDING_MODEL
)

from parser.candidate_parser import (
    CandidateParser
)


class SemanticFeatureExtractor:

    def __init__(self):

        print(
            "[Semantic] Loading embedding model..."
        )

        self.model = (
            SentenceTransformer(
                EMBEDDING_MODEL
            )
        )

        self.parser = (
            CandidateParser()
        )

        self.jd_embedding = None

        print(
            "[Semantic] Model Loaded"
        )

    # =====================================================
    # BUILD JD EMBEDDING
    # =====================================================

    def build_jd_embedding(
        self,
        jd_text: str
    ):

        self.jd_embedding = (
            self.model.encode(
                jd_text,
                normalize_embeddings=True,
                show_progress_bar=False
            )
        )

        return self.jd_embedding

    # =====================================================
    # BUILD CANDIDATE EMBEDDING
    # =====================================================

    def build_candidate_embedding(
        self,
        candidate
    ):

        candidate_text = (
            self.parser.build_candidate_text(
                candidate
            )
        )

        embedding = (
            self.model.encode(
                candidate_text,
                normalize_embeddings=True,
                show_progress_bar=False
            )
        )

        return embedding

    # =====================================================
    # COSINE SIMILARITY
    # =====================================================

    def compute_similarity(
        self,
        jd_embedding,
        candidate_embedding
    ):

        similarity = cosine_similarity(

            [jd_embedding],

            [candidate_embedding]

        )[0][0]

        return float(
            similarity
        )

    # =====================================================
    # MAIN SCORING METHOD
    # =====================================================

    def compute_score(
        self,
        jd_text,
        candidate
    ):

        """
        Returns score between:

        0 - 100
        """

        # ---------------------------------------------
        # Build JD embedding once
        # ---------------------------------------------

        if self.jd_embedding is None:

            self.build_jd_embedding(
                jd_text
            )

        # ---------------------------------------------
        # Candidate embedding
        # ---------------------------------------------

        candidate_embedding = (
            self.build_candidate_embedding(
                candidate
            )
        )

        # ---------------------------------------------
        # Similarity
        # ---------------------------------------------

        similarity = (
            self.compute_similarity(
                self.jd_embedding,
                candidate_embedding
            )
        )

        # ---------------------------------------------
        # Convert to %
        # ---------------------------------------------

        score = similarity * 100

        score = max(
            0,
            min(score, 100)
        )

        return round(
            score,
            2
        )

    # =====================================================
    # BATCH MODE
    # =====================================================

    def compute_batch_scores(
        self,
        jd_text,
        candidates
    ):

        """
        Faster scoring
        for large candidate pools.
        """

        if self.jd_embedding is None:

            self.build_jd_embedding(
                jd_text
            )

        candidate_texts = []

        for candidate in candidates:

            candidate_texts.append(

                self.parser.build_candidate_text(
                    candidate
                )

            )

        embeddings = (
            self.model.encode(
                candidate_texts,
                normalize_embeddings=True,
                batch_size=128,
                show_progress_bar=True
            )
        )

        similarities = cosine_similarity(

            [self.jd_embedding],

            embeddings

        )[0]

        scores = []

        for value in similarities:

            scores.append(

                round(
                    float(value) * 100,
                    2
                )

            )

        return scores

    # =====================================================
    # DEBUG METHOD
    # =====================================================

    def explain_similarity(
        self,
        jd_text,
        candidate
    ):

        score = self.compute_score(
            jd_text,
            candidate
        )

        summary = (
            self.parser.get_candidate_summary(
                candidate
            )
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

            "semantic_score":
                score
        }

    # =====================================================
    # NORMALIZATION
    # =====================================================

    def normalize_score(
        self,
        score
    ):

        """
        Safety method
        """

        return float(

            np.clip(
                score,
                0,
                100
            )

        )