"""Shows, for each question, what the old 0.10 rule and the trained classifier decide (no LLM calls).
Run inside the API container:
    docker exec -w /app doculens-api-1 python -m ml.compare_questions "LumenBay_Makerspace_Handbook.pdf" "Who is Priya?" ...
"""
import sys
from app.api.search import search_chunks, rerank_scores
from app.api.answerability import MODEL, THRESHOLD, compute_features, answer_probability

source, questions = sys.argv[1], sys.argv[2:]
print(f"{'old rule':>9} {'classifier':>11}  question")
for q in questions:
    results = search_chunks(q, top_K=20, source_filter=source)
    p = answer_probability(compute_features(q, results, rerank_scores(q, results)), MODEL)
    old = "answer" if results[0][2] >= THRESHOLD else "REFUSE"
    new = "answer" if p >= MODEL["decision_threshold"] else "REFUSE"
    flag = "  <-- different" if old != new else ""
    print(f"{old:>9} {new:>7} {p:.2f}  (score {results[0][2]:.3f})  {q}{flag}")
