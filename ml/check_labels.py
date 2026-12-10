"""Checks every training label against the document text stored in the database.
Run inside the API container:  docker exec -w /app doculens-api-1 python -m ml.check_labels"""
import os
import psycopg2
from ml.questions import training_set

conn = psycopg2.connect(os.environ["DATABASE_URL"])
cur = conn.cursor()
problems = 0
rows = training_set()
for r in rows:
    if r["phrase"] is None:
        continue
    cur.execute("SELECT count(*) FROM documents WHERE source = %s AND content ILIKE %s",
                (r["source"], f"%{r['phrase']}%"))
    found = cur.fetchone()[0] > 0
    if (r["label"] == 1 and not found) or (r["label"] == 0 and found):
        problems += 1
        print(f"LABEL PROBLEM ({r['kind']}): {r['question']!r} phrase={r['phrase']!r} found={found}")
print(f"checked {len(rows)} questions, {problems} problems")
