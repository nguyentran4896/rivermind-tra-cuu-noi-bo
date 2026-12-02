#!/usr/bin/env python3
"""Chạy hai cách chọn nguồn trên cùng bộ câu hỏi tiếng Việt."""

import json
import re
import unicodedata
from pathlib import Path


def words(text):
    normalized = unicodedata.normalize("NFC", text.casefold())
    return set(re.findall(r"[^\W_]+", normalized))


def rank(documents, question):
    query = words(question)
    scored = [(len(query & words(doc["text"])), doc) for doc in documents]
    return sorted(scored, key=lambda item: item[0], reverse=True)


def nearest_source(documents, case):
    hits = rank(documents, case["question"])
    return hits[0][1] if hits and hits[0][0] else None


def eligible_source(documents, case):
    allowed = [
        doc for doc in documents
        if doc["current"] and case["role"] in doc["roles"]
    ]
    hits = rank(allowed, case["question"])
    if not hits:
        return None
    score, source = hits[0]
    # Ngưỡng chỉ phục vụ bộ câu hỏi này. Bỏ qua kết quả đồng điểm vì chưa rõ nguồn.
    if score < 3 or (len(hits) > 1 and hits[1][0] == score):
        return None
    return source


def evaluate(documents, cases, pick_source):
    results = []
    for case in cases:
        chosen = pick_source(documents, case)
        result = chosen["id"] if chosen else None
        results.append((case["id"], result, result == case["expected"], chosen))
    return results


def main():
    fixture = Path(__file__).with_name("cases.json")
    data = json.loads(fixture.read_text(encoding="utf-8"))
    cases = data["cases"]
    base = evaluate(data["documents"], cases, nearest_source)
    guarded = evaluate(data["documents"], cases, eligible_source)

    print("Mã     Chỉ xếp hạng             Lọc trước                Kỳ vọng")
    for case, left, right in zip(cases, base, guarded):
        wanted = case["expected"] or "dừng"
        print(f"{case['id']:<6} {left[1] or 'dừng':<23} {right[1] or 'dừng':<24} {wanted}")

    for label, results in [("Chỉ xếp hạng", base), ("Lọc trước", guarded)]:
        correct = sum(result[2] for result in results)
        stale = sum(bool(doc and not doc["current"]) for _, _, _, doc in results)
        forbidden = sum(
            bool(doc and case["role"] not in doc["roles"])
            for case, (_, _, _, doc) in zip(cases, results)
        )
        stopped = sum(
            expected["expected"] is None and chosen is None
            for expected, (_, chosen, _, _) in zip(cases, results)
        )
        expected_stops = sum(case["expected"] is None for case in cases)
        print(
            f"{label}: đúng {correct}/{len(cases)}, nguồn cũ {stale}, "
            f"nguồn ngoài quyền {forbidden}, dừng đúng {stopped}/{expected_stops}."
        )


if __name__ == "__main__":
    main()
