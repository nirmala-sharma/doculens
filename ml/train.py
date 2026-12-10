"""Trains and compares answerability classifiers against the original 0.10 rule.
Run locally (needs scikit-learn, used only for training, not by the app):
    venv/bin/python -m ml.train
"""
import json
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import RepeatedStratifiedKFold

VECTOR_ONLY = ["top_vec", "vec_gap", "mean_top5_vec", "n_words"]
WITH_RERANK = VECTOR_ONLY + ["top_rerank", "rerank_gap"]

MODELS = {
    "Logistic regression": lambda: make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)),
    "Decision tree (depth 3)": lambda: DecisionTreeClassifier(max_depth=3, random_state=0),
    "Neural network (MLP 16)": lambda: make_pipeline(StandardScaler(), MLPClassifier((16,), max_iter=3000, random_state=0)),
}


def load(name):
    return json.load(open(f"ml/data_{name}.json"))


def matrix(rows, feats):
    return np.array([[r[f] for f in feats] for r in rows]), np.array([r["label"] for r in rows])


def metrics(y, pred):
    y, pred = np.asarray(y), np.asarray(pred)
    return {
        "accuracy": float((y == pred).mean()),
        "wrong_refusals": int(((y == 1) & (pred == 0)).sum()),   # answer was there, but refused
        "wrong_answers": int(((y == 0) & (pred == 1)).sum()),    # answer not there, but let through
        "n": int(len(y)),
    }


def rule(rows):
    return [1 if r["top_vec"] >= 0.10 else 0 for r in rows]


def cross_validate(make, X, y):
    accs, wr, wa = [], 0, 0
    for tr, te in RepeatedStratifiedKFold(n_splits=5, n_repeats=5, random_state=0).split(X, y):
        m = make().fit(X[tr], y[tr])
        r = metrics(y[te], m.predict(X[te]))
        accs.append(r["accuracy"]); wr += r["wrong_refusals"]; wa += r["wrong_answers"]
    return {"cv_accuracy": float(np.mean(accs)), "cv_std": float(np.std(accs)),
            "cv_wrong_refusals_per_run": wr / 5, "cv_wrong_answers_per_run": wa / 5}


if __name__ == "__main__":
    train, test = load("train"), load("test")
    results = []

    y_tr = np.array([r["label"] for r in train])
    r_cv = metrics(y_tr, rule(train))
    r_te = metrics([r["label"] for r in test], rule(test))
    results.append({"model": "Fixed rule (score >= 0.10)", "features": "top_vec only",
                    "cv_accuracy": r_cv["accuracy"], "cv_std": 0.0,
                    "cv_wrong_refusals_per_run": r_cv["wrong_refusals"], "cv_wrong_answers_per_run": r_cv["wrong_answers"],
                    **{f"test_{k}": v for k, v in r_te.items()}})

    for fname, feats in (("vector only", VECTOR_ONLY), ("vector + rerank", WITH_RERANK)):
        X, y = matrix(train, feats)
        Xt, yt = matrix(test, feats)
        for mname, make in MODELS.items():
            cv = cross_validate(make, X, y)
            te = metrics(yt, make().fit(X, y).predict(Xt))
            results.append({"model": mname, "features": fname, **cv, **{f"test_{k}": v for k, v in te.items()}})

    print(f"{'model':28} {'features':16} {'CV acc':>12} {'CV wrongRef':>11} {'CV wrongAns':>11} | {'TEST acc':>8} {'wrongRef':>8} {'wrongAns':>8}")
    for r in results:
        print(f"{r['model']:28} {r['features']:16} {r['cv_accuracy']:.3f}±{r['cv_std']:.3f} {r['cv_wrong_refusals_per_run']:>11.1f} {r['cv_wrong_answers_per_run']:>11.1f} | "
              f"{r['test_accuracy']:>8.3f} {r['test_wrong_refusals']:>8} {r['test_wrong_answers']:>8}")
    json.dump(results, open("ml/results.json", "w"), indent=1)
    print("\nrule on training data counts wrong refusals/answers over all", len(train), "questions (not per fold).")


def export_logistic(train, path="app/models/answerability.json"):
    """Trains the chosen model (logistic regression, vector + rerank features) on ALL
    training questions and saves it as plain weights, so the app needs no scikit-learn."""
    from datetime import date
    X, y = matrix(train, WITH_RERANK)
    model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)).fit(X, y)
    scaler, lr = model[0], model[-1]
    # Fold the scaling into the weights: w * (x - mean) / std  ->  (w / std) * x - w * mean / std
    w = lr.coef_[0] / scaler.scale_
    b = lr.intercept_[0] - float((lr.coef_[0] * scaler.mean_ / scaler.scale_).sum())
    out = {
        "model": "logistic regression",
        "trained_on": f"{len(train)} labelled questions from 5 documents",
        "date": date.today().isoformat(),
        "weights": {f: float(v) for f, v in zip(WITH_RERANK, w)},
        "bias": float(b),
        "decision_threshold": 0.5,
        "standardized_weights": {f: round(float(v), 3) for f, v in zip(WITH_RERANK, lr.coef_[0])},
    }
    json.dump(out, open(path, "w"), indent=1)
    # Check the exported weights give exactly the same predictions as scikit-learn
    p_sk = model.predict_proba(X)[:, 1]
    p_json = 1 / (1 + np.exp(-(X @ w + b)))
    assert np.allclose(p_sk, p_json), "exported weights do not match the trained model"
    print(f"saved {path} (checked: exported weights match scikit-learn)")


if __name__ == "__main__":
    export_logistic(load("train"))
