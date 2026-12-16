"""T5 : recherche des passages les plus proches d'une question."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from rag.retrieve import Retriever  # noqa: E402

question = sys.argv[1] if len(sys.argv) > 1 else "Comment t\u00e9l\u00e9charger le mod\u00e8le de langage ?"
tp = sys.argv[2] if len(sys.argv) > 2 else None
hits = Retriever().search(question, k=4, tp=tp)
for h in hits:
    print(f"{h.score:.2f}  {h.tp:<5}  {h.source} :: {h.section}")
