"""2026-10-21 freshman-onboarding package: OCR provenance and pending snapshot integrity."""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path
from typing import Any, cast

from campuspilot.knowledge_release import read_candidate
from campuspilot.rag import KnowledgeSnapshot, RetrievalFilters, digest
from campuspilot.retrieval.bm25 import BM25Retriever

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "cdut"
PACKAGE = DATA / "rag" / "packages" / "pending-20261021-freshman"
CANDIDATE = DATA / "rag" / "candidates" / "pending-20261021-freshman"
BASE = DATA / "rag" / "candidates" / "pending-20261020" / "snapshot.json"


def package_sources() -> list[dict[str, Any]]:
    return cast(list[dict[str, Any]], json.loads((PACKAGE / "sources.json").read_bytes()))


def package_chunks() -> list[dict[str, Any]]:
    return [
        json.loads(line)
        for line in (PACKAGE / "chunks.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def test_freshman_package_provenance_and_hashes() -> None:
    sources = package_sources()
    chunks = package_chunks()
    assert len(sources) == 10
    assert len(chunks) == 45
    by_id = {s["source_id"]: s for s in sources}
    assert len(by_id) == len(sources)
    for source in sources:
        assert source["verification_status"] == "pending"
        assert source["reviewer"] == ""
        assert source["verified_at"] is None
        assert source["url"].startswith("https://")
        assert source["publisher"]
    for chunk in chunks:
        assert chunk["source_id"] in by_id
        assert chunk["verification_status"] == "pending"
        assert chunk["reviewer"] == ""
        assert chunk["verified_at"] is None
        assert chunk["approval_id"] == "PENDING-2026-10-21-FRESHMAN"
        assert digest(chunk["text"].encode()) == chunk["text_sha256"]
        assert chunk["text"].strip()


def test_freshman_candidate_extends_previous_pending_snapshot() -> None:
    base = KnowledgeSnapshot.model_validate_json(BASE.read_bytes())
    candidate = read_candidate(CANDIDATE)
    assert candidate.pending
    assert len(candidate.sources) == len(base.sources) + 10
    assert len(candidate.chunks) == len(base.chunks) + 45
    assert {s.source_id for s in base.sources} <= {s.source_id for s in candidate.sources}
    assert {c.chunk_id for c in base.chunks} <= {c.chunk_id for c in candidate.chunks}
    assert candidate.version != base.version


def test_freshman_key_facts_and_ocr_flags() -> None:
    chunks = {c["chunk_id"]: c for c in package_chunks()}
    assert chunks["cdut:chunk:fresh2026:01"]["ocr"] is True
    assert chunks["cdut:chunk:fresh2026:01"]["stale"] is True
    assert "2026年8月29日—30日" in chunks["cdut:chunk:fresh2026:01"]["text"]
    assert "理工大学站（E口）" in chunks["cdut:chunk:fresh2026:03"]["text"]
    assert "6240" in chunks["cdut:chunk:fresh2026:09"]["text"]
    assert "75000" in chunks["cdut:chunk:fresh2026:09"]["text"]
    assert "590.00元/套" in chunks["cdut:chunk:fresh2026:12"]["text"]
    assert "23:00" in chunks["cdut:chunk:fresh2026:20"]["text"]
    assert "报销比例60%" in chunks["cdut:chunk:fresh2026:24"]["text"]
    assert "028-84078740" in chunks["cdut:chunk:fresh2026:26"]["text"]
    assert (
        "https://bsdt.cdut.edu.cn/EIP/nonlogin/homePage.htm"
        in chunks["cdut:chunk:fresh2026:35"]["text"]
    )
    assert "https://faculty.cdut.edu.cn/" in chunks["cdut:chunk:fresh2026:37"]["text"]
    assert "激活账号" in chunks["cdut:chunk:fresh2026:38"]["text"]
    assert "135项服务" in chunks["cdut:chunk:fresh2026:39"]["text"]
    assert "安全邮箱" in chunks["cdut:chunk:fresh2026:40"]["text"]
    assert "在线报到" in chunks["cdut:chunk:fresh2026:41"]["text"]
    assert "结核筛查" in chunks["cdut:chunk:fresh2026:42"]["text"]
    assert "028-84075525" in chunks["cdut:chunk:fresh2026:43"]["text"]
    assert "mail.stu.cdut.edu.cn" in chunks["cdut:chunk:fresh2026:44"]["text"]
    assert chunks["cdut:chunk:fresh2026:45"]["kind"] == "index_only"
    assert sum(1 for c in chunks.values() if c["ocr"]) == 29


def test_freshman_retrieval_hits_current_guidance() -> None:
    snapshot = KnowledgeSnapshot.model_validate_json((CANDIDATE / "snapshot.json").read_bytes())
    retriever = BM25Retriever(snapshot)
    filters = RetrievalFilters(today=date(2026, 10, 21))
    cases = {
        "新生什么时候报到": "cdut:chunk:fresh2026:01",
        "到学校怎么坐地铁": "cdut:chunk:fresh2026:03",
        "学费多少钱": "cdut:chunk:fresh2026:09",
        "户口迁移怎么办": "cdut:chunk:fresh2026:05",
        "宿舍几点关门": "cdut:chunk:fresh2026:20",
        "砚湖易办怎么登录": "cdut:chunk:fresh2026:35",
        "统一身份认证怎么激活": "cdut:chunk:fresh2026:38",
        "统一身份认证安全手机换了怎么办": "cdut:chunk:fresh2026:40",
        "心理难受想找心理老师聊聊": "cdut:chunk:fresh2026:43",
        "学生邮箱怎么激活": "cdut:chunk:fresh2026:44",
        "新生入学先做什么": "cdut:chunk:fresh2026:45",
        "新生体检要查什么": "cdut:chunk:fresh2026:42",
        "迎新网怎么在线报到": "cdut:chunk:fresh2026:41",
    }
    for query, expected in cases.items():
        hits = retriever.search(query, filters, 4)
        assert hits and hits[0].chunk.chunk_id == expected, (
            query,
            [h.chunk.chunk_id for h in hits],
        )
