# LLM Prompt Evaluation & Regression Testing Framework

## Problem
LLM outputs are non-deterministic and sensitive to prompt or model changes. This project detects output regressions using semantic similarity and rule-based evaluation.

## Features
- Prompt versioning
- Semantic similarity scoring
- Rule-based output validation
- Automated regression detection

## Architecture
Prompt → Model Runner → Evaluators → Regression Detector → Report

## How to Run
1. Set OPENAI_API_KEY
2. Install dependencies
3. Run `python main.py`

## Sample Output
Displays semantic score, rule pass/fail, and regression flag.

## Future Improvements
- LLM-as-a-judge
- CI integration
- Streamlit dashboard

## Advanced Evaluation
- Semantic similarity scoring
- Rule-based validation
- LLM-as-a-Judge scoring
- CI-compatible pass/fail execution
- REST API via FastAPI