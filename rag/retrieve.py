"""Recherche des passages les plus proches d'une question."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, cast

from rag.index import Embedder, get_collection


@dataclass
class Hit:
    texte: str
    source: str
    section: str
    tp: str
    score: float          # similarité cosinus, 1 = identique


class Retriever:
    def __init__(self, emb: Embedder | None = None, col=None) -> None:
        self.emb = emb or Embedder()
        self.col = col if col is not None else get_collection()

    def search(self, question: str, k: int = 4, tp: str | None = None) -> list[Hit]:
        where = {"tp": tp} if tp else None
        res = self.col.query(query_embeddings=self.emb.encode([question]), n_results=k, where=cast(Any, where))
        documents = cast("list[list[str]]", res["documents"])
        metadatas = cast("list[list[dict[str, str]]]", res["metadatas"])
        distances = cast("list[list[float]]", res["distances"])
        if not documents or not metadatas or not distances:
            return []
        hits = []
        for doc, meta, dist in zip(documents[0], metadatas[0], distances[0], strict=True):
            hits.append(Hit(doc, meta["source"], meta["section"], meta["tp"], score=1.0 - dist))
        return hits
