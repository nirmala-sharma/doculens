"""
Answerability classifier: decides whether the document can answer a question.

It replaces the old fixed rule (refuse if the best vector score < 0.10) with a small
logistic regression model trained on my own labelled questions (see ml/).
The trained weights live in app/models/answerability.json, so running the model is
just a weighted sum and a sigmoid: no extra library and almost no memory.

Safety: if the model file is missing or anything goes wrong, it falls back to the old
0.10 rule. Set GUARDRAIL_MODE=threshold to use the old rule on purpose.
"""
import json
import math
import os
from pathlib import Path

THRESHOLD = 0.10   # the original rule, kept as the fallback
MODEL_PATH = Path(__file__).resolve().parents[1] / "models" / "answerability.json"
FEATURE_NAMES = ["top_vec", "vec_gap", "mean_top5_vec", "n_words", "top_rerank", "rerank_gap"]


def compute_features(question, results, rerank_scores):
    """results: vector search rows (source, content, score, page), best first.
    rerank_scores: one cross-encoder score per row. Used by training (ml/) and by the app,
    so both always compute features the same way."""
    vec = [r[2] for r in results]
    rr = sorted(rerank_scores, reverse=True)
    top5 = vec[:5]
    return {
        "top_vec": vec[0],
        "vec_gap": vec[0] - vec[1] if len(vec) > 1 else 0.0,
        "mean_top5_vec": sum(top5) / len(top5),
        "n_words": len(question.split()),
        "top_rerank": rr[0],
        "rerank_gap": rr[0] - rr[1] if len(rr) > 1 else 0.0,
    }


def load_model(path=MODEL_PATH):
    try:
        with open(path) as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


MODEL = load_model()


def answer_probability(features, model):
    z = model["bias"] + sum(model["weights"][name] * features[name] for name in model["weights"])
    return 1 / (1 + math.exp(-z))


def use_classifier():
    return os.getenv("GUARDRAIL_MODE", "classifier") == "classifier" and MODEL is not None


def should_answer(question, results, rerank_scores):
    """True if DocuLens should answer, False if it should refuse."""
    if not use_classifier():
        return results[0][2] >= THRESHOLD
    try:
        p = answer_probability(compute_features(question, results, rerank_scores), MODEL)
        print(f"[guardrail] answer probability {p:.2f}")
        return p >= MODEL["decision_threshold"]
    except Exception as e:     # never let the classifier break the app
        print(f"[guardrail] classifier failed, using 0.10 rule: {e}")
        return results[0][2] >= THRESHOLD
