"""2026-10-20 knowledge expansion: provenance, hashes and pending snapshot integrity."""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path
from typing import Any, cast

from campuspilot.knowledge import KnowledgeQuery, KnowledgeStore
from campuspilot.knowledge_release import read_candidate
from campuspilot.rag import KnowledgeSnapshot, digest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "cdut"
PACKAGE = DATA / "rag" / "packages" / "pending-20261020"
CANDIDATE = DATA / "rag" / "candidates" / "pending-20261020"
BASE = DATA / "rag" / "approved-20261011b" / "snapshot.json"


def package_sources() -> list[dict[str, Any]]:
    return cast(list[dict[str, Any]], json.loads((PACKAGE / "sources.json").read_bytes()))


def package_chunks() -> list[dict[str, Any]]:
    return [
        json.loads(line)
        for line in (PACKAGE / "chunks.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def test_package_provenance_and_hashes() -> None:
    sources = package_sources()
    chunks = package_chunks()
    assert len(sources) == 10
    assert len(chunks) == 32
    by_id = {s["source_id"]: s for s in sources}
    assert len(by_id) == len(sources)
    for source in sources:
        assert source["verification_status"] == "pending"
        assert source["reviewer"] == ""
        assert source["verified_at"] is None
        assert source["url"].startswith("https://")
        assert source["publisher"]
        assert source["applicability"]
    for chunk in chunks:
        assert chunk["source_id"] in by_id
        assert chunk["verification_status"] == "pending"
        assert chunk["reviewer"] == ""
        assert chunk["verified_at"] is None
        assert chunk["approval_id"] == "PENDING-2026-10-20"
        assert digest(chunk["text"].encode()) == chunk["text_sha256"]
        assert chunk["text"].strip()
        assert len(chunk["text"]) <= 8000


def test_pending_candidate_extends_base_without_removing_evidence() -> None:
    base = KnowledgeSnapshot.model_validate_json(BASE.read_bytes())
    candidate = read_candidate(CANDIDATE)
    assert candidate.pending
    assert len(candidate.sources) == len(base.sources) + 10
    assert len(candidate.chunks) == len(base.chunks) + 32
    assert {s.source_id for s in base.sources} <= {s.source_id for s in candidate.sources}
    assert {c.chunk_id for c in base.chunks} <= {c.chunk_id for c in candidate.chunks}
    assert candidate.version != base.version
    new_sources = {s.source_id for s in candidate.sources} - {s.source_id for s in base.sources}
    assert len(new_sources) == 10
    new_chunks = {c.chunk_id for c in candidate.chunks} - {c.chunk_id for c in base.chunks}
    assert len(new_chunks) == 32


def test_key_facts_and_unknowns_are_preserved() -> None:
    chunks = {c["chunk_id"]: c for c in package_chunks()}
    card = chunks["cdut:chunk:expand-card:02"]["text"]
    assert "余额大于20元" in card
    assert "未列出补卡工本费" in card
    assert "5—20倍" in chunks["cdut:chunk:expand-lib:02"]["text"]
    assert "40本" in chunks["cdut:chunk:expand-lib:01"]["text"]
    assert "2026年12月12日" in chunks["cdut:chunk:expand-cet:01"]["text"]
    assert "9月28日17:00" in chunks["cdut:chunk:expand-cet:02"]["text"]
    assert "2500元/人·年" in chunks["cdut:chunk:expand-scholarship:01"]["text"]
    assert "松林2号公寓102" in chunks["cdut:chunk:expand-dorm:01"]["text"]
    assert "028-84077110" in chunks["cdut:chunk:expand-repair:01"]["text"]


def test_legacy_records_cover_high_frequency_questions() -> None:
    store = KnowledgeStore.load(DATA / "knowledge.json")
    today = date(2026, 10, 20)
    cases = {
        "校园卡丢了怎么补办": "cdut:knowledge:campus-card-2024",
        "食堂几点开门": "cdut:knowledge:canteen-hours",
        "图书馆借几本书": "cdut:knowledge:library-borrowing-current",
        "四六级什么时候考": "cdut:knowledge:cet-2026h2",
        "换寝室找谁": "cdut:knowledge:dorm-adjustment",
        "档案怎么查": "cdut:knowledge:archive-service",
    }
    for question, expected in cases.items():
        hits = store.search(KnowledgeQuery(query=question), today)
        assert hits and hits[0].record_id == expected, (question, [h.record_id for h in hits])
    old = next(r for r in store.records if r.record_id == "cdut:knowledge:library-borrowing")
    new = next(
        r for r in store.records if r.record_id == "cdut:knowledge:library-borrowing-current"
    )
    assert old.record_id in new.supersedes
