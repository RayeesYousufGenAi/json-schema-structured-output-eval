# Interview Preparation — `json-schema-structured-output-eval`

- **Category:** LLM Evaluation and AI Training
- **Target Role:** Prompt / Structured Output Evaluator
- **Problem Solved:** Validates raw LLM JSON output for root object structure, required keys, Python runtime types, and allowed enum values.
- **Testing Strategy:** Deterministic offline tests (`1/1` passing via `PYTHONPATH=src python3 -m unittest discover -s tests -v`).
- **Security & Privacy:** No hardcoded credentials; operates on synthetic or isolated test fixtures.
