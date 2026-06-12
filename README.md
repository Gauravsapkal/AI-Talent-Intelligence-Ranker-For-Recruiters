<<<<<<< HEAD
# AI Talent Intelligence Ranker

## Overview

AI Talent Intelligence Ranker is a hybrid candidate ranking system built for the Redrob AI Hiring Challenge.

Traditional ATS systems rely heavily on keyword matching. This project uses semantic understanding, behavioral intelligence, career analysis, product engineering signals, and risk detection to identify candidates who genuinely fit a role.

The target role is Senior AI Engineer at Redrob AI.

## Features

### Semantic Matching

Uses Sentence Transformers embeddings to understand candidate-job similarity beyond keywords.

### Skill Analysis

Scores candidates on:

* Retrieval Systems
* Ranking Systems
* Embeddings
* LLM Engineering
* Vector Databases
* Evaluation Frameworks
* Python

### Career Analysis

Rewards:

* AI Engineers
* ML Engineers
* NLP Engineers
* Applied Scientists

Penalizes:

* Non-technical careers
* Manager-only profiles
* Research-only backgrounds

### Behavioral Intelligence

Uses:

* Recruiter Response Rate
* GitHub Activity
* Interview Completion Rate
* Offer Acceptance Rate
* Profile Completeness
* Recent Activity

### Product Fit Analysis

Detects:

* Production Systems
* Shipped Features
* Scale Experience
* User Impact
* Startup Experience
* Ownership

### Risk Detection

Penalizes:

* Inactive Candidates
* Long Notice Periods
* LangChain-only Profiles
* Research-only Profiles
* No GitHub Activity

## Project Structure

ai-talent-ranker/

├── main.py

├── config.py

├── requirements.txt

├── parser/

├── features/

├── scoring/

├── reasoning/

├── data/

└── output/

## Installation

pip install -r requirements.txt

## Dataset

Place the following files inside the data folder:

* candidates.jsonl
* candidate_schema.json
* job_description.md

## Run

python main.py

## Output

Generated file:

output/team_submission.csv

Columns:

* candidate_id
* rank
* score
* reasoning

## Scoring Formula

Final Score =

0.35 × Semantic Match

* 0.20 × Skill Match

* 0.15 × Career Fit

* 0.10 × Behavioral Score

* 0.20 × Product Fit

− Risk Penalty

## Challenge Constraints

* CPU Only
* No External APIs
* Top 100 Candidates
* Explainable Rankings

## Author

Gaurav Sapkal
=======
# AI-Talent-Intelligence-Ranker-For-Recruiters
>>>>>>> 2a0cce8521e2a840b890221c8ff777e55eeb265e
