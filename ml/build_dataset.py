"""Builds the feature dataset from the labelled questions.
Only reads from the database and runs the local embedding + reranker models (no LLM calls).
Run inside the API container:  docker exec -w /app doculens-api-1 python -m ml.build_dataset"""
import json
import time
from app.api.search import search_chunks, reranker
from app.api.answerability import compute_features
from ml.questions import training_set, test_set


def featurize(rows):
    out = []
    for r in rows:
        results = search_chunks(r["question"], top_K=20, source_filter=r["source"])
        t = time.time()
        scores = [float(s) for s in reranker.rerank(r["question"], [x[1] for x in results], batch_size=8)]
        rerank_ms = (time.time() - t) * 1000
        out.append({**r, **compute_features(r["question"], results, scores), "rerank_ms": round(rerank_ms, 1)})
    return out


if __name__ == "__main__":
    for name, rows in (("train", training_set()), ("test", test_set())):
        data = featurize(rows)
        with open(f"ml/data_{name}.json", "w") as f:
            json.dump(data, f, indent=1)
        print(f"{name}: {len(data)} questions, {sum(d['label'] for d in data)} answerable")
