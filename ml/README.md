# Answerability classifier

A small model I trained to decide **whether the uploaded document can answer a question**.
It replaces DocuLens's original guardrail, a fixed rule (`refuse if the best vector score < 0.10`).

## Why

The fixed rule made measurable mistakes. In the resume evaluation it refused
"What is LogSignals?" (score 0.097, just under 0.10) even though the answer was in the document,
and it let through on-topic questions whose answer was *not* in the document.

## How it was built

| Step | File | What it does |
|---|---|---|
| 1. Data | `questions.py` | 225 labelled training questions on 5 documents: 122 answerable, 43 near-miss (on topic but not in the document), 60 off-topic |
| 2. Label check | `check_labels.py` | Confirms every answerable question's evidence phrase **is** in the document and every near-miss phrase **is not** |
| 3. Features | `build_dataset.py` | Runs DocuLens's real search (top 20) and reranker for each question and records 6 features |
| 4. Train + compare | `train.py` | Old rule vs logistic regression, decision tree and a small neural network, with and without reranker features; 5-fold cross-validation (repeated 5×) and a held-out test |
| 5. Export | `train.py` | Saves the chosen model as plain weights in `app/models/answerability.json` |
| 6. End-to-end | `evaluate_end_to_end.py` | Old rule vs classifier through the full pipeline, using the existing evaluation questions |

**Features:** best vector score, gap between the 1st and 2nd vector scores, mean of the top 5 vector scores,
question length, best reranker score, and the reranker gap.

**Held-out test set:** the 31 questions from `tests/evaluation.py` and `tests/evaluation_resume.py`.
They were never used for training.

## Results

| Model | Features | Cross-validation accuracy | Held-out test (31) |
|---|---|---|---|
| Old rule (score ≥ 0.10) | vector score | 75.6% | 90.3% |
| Logistic regression | vector only | 78.1% | 90.3% |
| **Logistic regression** | **vector + reranker** | **86.8%** | **93.5%** |
| Decision tree (depth 3) | vector + reranker | 86.0% | 93.5% |
| Neural network (MLP, 16) | vector + reranker | 87.5% | 90.3% |

On 225 questions, wrong answers let through fell from **41 to 16**, and wrong refusals from **14 to 13**.

**Chosen model:** logistic regression with reranker features. It tied for the best held-out score, was within
1 point of the best cross-validation score, and is the simplest to explain. In the app it is just a weighted sum,
so it needs no extra library and almost no memory, which matters on a 512 MB server.

**What it learned:** the reranker score is by far the strongest signal (standardized weight 2.54, versus ±0.3
or less for every other feature). Vector similarity alone, which is all the old rule used, is a weak judge of
whether a document can answer.

**End-to-end (full pipeline with the LLM, Normal mode, run on 2026-12-09):**

| Suite | Old rule | Classifier |
|---|---|---|
| NumPy (20 questions) | 20/20 | 20/20 |
| Resume (11 harder questions) | 8/11 | 9/11 |

- Fixed by the classifier: "What is LogSignals?" is now answered (the old rule refused it).
- "What is Nirmala's salary expectation?" passed in both runs, but the old rule only passed because the LLM
  refused afterwards. The classifier refuses it before calling the LLM (848 ms → 253 ms).
- New mistake: "What did Nirmala contribute to Center Randomize?" is now refused.
- Still failing with both: "What accuracy did Digit Detective achieve?".
- "Which programming languages does Nirmala know?" was answered in both runs. It failed under the old rule
  only because the LLM's answer missed a keyword, which is LLM variation, not the guardrail.

**Trade-off:** refusals now also run the reranker. On the small resume, refusals take about the same time
(227 ms → 243 ms), but on the 721-page NumPy guide, whose chunks are long, they went from about 15 ms to about 1.4 s.
Answers are not slower, because the reranker scores are computed once and reused.

**Limits:** the held-out test set is small (31 questions), so a difference of one question is about 3 points.
The model was trained on 5 documents; more varied documents would make it more reliable.

## Safety in the app

- If the model file is missing or anything fails, `app/api/answerability.py` falls back to the old 0.10 rule.
- Set `GUARDRAIL_MODE=threshold` to use the old rule on purpose.
- Agent mode is unchanged.
- Unit tests: `tests/test_answerability.py`.

## Rebuild from scratch

```bash
docker compose up -d                                              # app + database running
docker exec -w /app doculens-api-1 python -m ml.check_labels       # 0 problems expected
docker exec -w /app doculens-api-1 python -m ml.build_dataset      # writes ml/data_train.json, ml/data_test.json
venv/bin/python -m ml.train                                        # compares models, exports app/models/answerability.json
docker exec -w /app doculens-api-1 python -m ml.evaluate_end_to_end   # optional, calls the LLM (about 15 minutes)
```

`train.py` needs scikit-learn in your local environment. The app itself does not.
