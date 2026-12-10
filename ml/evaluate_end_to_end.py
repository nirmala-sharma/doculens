"""End-to-end comparison: old 0.10 rule vs trained classifier, through the real pipeline (with the LLM).
Uses the exact questions and pass rules of tests/evaluation.py and tests/evaluation_resume.py (Normal mode).
Run inside the API container:  docker exec -w /app doculens-api-1 python -m ml.evaluate_end_to_end
Results are saved to ml/end_to_end_results.json (the original evaluation result files are not touched)."""
import json
import os
import time
from app.api.ask import get_answer
from tests.evaluation import TEST_CASES as NUMPY_CASES
from tests.evaluation_resume import TEST_CASES as RESUME_CASES

SUITES = {
    "numpy": ("numpy-user.pdf", [(q, kws, "any", should) for q, kws, should in NUMPY_CASES]),
    "resume": ("Nirmala_Sharma_Resume_SoftwareEngineering.pdf", RESUME_CASES),
}


def passed(resp, keywords, mode, should_answer):
    answered = len(resp["sources"]) > 0
    if not should_answer:
        return not answered
    text = resp["answer"].lower()
    hits = [k.lower() in text for k in keywords]
    return answered and (all(hits) if mode == "all" else any(hits))


summary = {}
for guardrail in ("threshold", "classifier"):
    os.environ["GUARDRAIL_MODE"] = guardrail
    for suite, (source, cases) in SUITES.items():
        rows = []
        for q, kws, mode, should in cases:
            for attempt in range(4):
                try:
                    t = time.time(); resp = get_answer(q, source_filter=source); ms = round((time.time() - t) * 1000)
                    break
                except Exception as e:          # Groq rate limit: wait and retry
                    print("  retrying after error:", str(e)[:80]); time.sleep(60)
            ok = passed(resp, kws, mode, should)
            rows.append({"question": q, "should_answer": should, "passed": ok, "answered": len(resp["sources"]) > 0,
                         "latency_ms": ms, "answer": resp["answer"][:160]})
            print(f"[{guardrail}/{suite}] {'PASS' if ok else 'FAIL'} {ms:>6} ms  {q}", flush=True)
            if resp["sources"]:
                time.sleep(15)                  # stay under the Groq free-tier token limit
        refusals = [r["latency_ms"] for r in rows if not r["answered"]]
        summary[f"{guardrail}/{suite}"] = {
            "passed": sum(r["passed"] for r in rows), "total": len(rows),
            "avg_refusal_ms": round(sum(refusals) / len(refusals)) if refusals else None, "rows": rows}
        print(f"== {guardrail}/{suite}: {summary[f'{guardrail}/{suite}']['passed']}/{len(rows)}", flush=True)

json.dump(summary, open("ml/end_to_end_results.json", "w"), indent=1, ensure_ascii=False)
print("saved ml/end_to_end_results.json")
