import app.api.answerability as ans

# Fake vector search rows: (source, content, score, page)
def rows(*scores):
    return [("a.pdf", f"text {i}", s, 1) for i, s in enumerate(scores)]


def test_model_file_loads_with_all_features():
    assert ans.MODEL is not None
    assert set(ans.MODEL["weights"]) == set(ans.FEATURE_NAMES)


def test_strong_reranker_match_is_answered(monkeypatch):
    monkeypatch.setenv("GUARDRAIL_MODE", "classifier")
    # Low vector score (the old rule would refuse), but the reranker is confident
    assert ans.should_answer("What is LogSignals?", rows(0.097, 0.09, 0.08), [4.0, -6.0, -8.0])


def test_no_reranker_match_is_refused(monkeypatch):
    monkeypatch.setenv("GUARDRAIL_MODE", "classifier")
    assert not ans.should_answer("What is the capital of France?", rows(0.05, 0.04, 0.03), [-11.0, -11.2, -11.5])


def test_threshold_mode_uses_old_rule(monkeypatch):
    monkeypatch.setenv("GUARDRAIL_MODE", "threshold")
    assert ans.should_answer("q", rows(0.11), None)
    assert not ans.should_answer("q", rows(0.09), None)


def test_falls_back_to_old_rule_without_model(monkeypatch):
    monkeypatch.setattr(ans, "MODEL", None)
    assert not ans.use_classifier()
    assert not ans.should_answer("q", rows(0.09), None)


def test_falls_back_if_classifier_errors(monkeypatch):
    monkeypatch.setenv("GUARDRAIL_MODE", "classifier")
    monkeypatch.setattr(ans, "MODEL", {"weights": {"missing_feature": 1.0}, "bias": 0, "decision_threshold": 0.5})
    assert ans.should_answer("q", rows(0.2), [1.0])   # error -> 0.10 rule -> 0.2 passes
