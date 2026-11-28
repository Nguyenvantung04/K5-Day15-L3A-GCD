"""Công cụ của bài toán — Tra cứu đoạn bài giảng pre-class."""
import json
import os
import re
from tracing import tool, TOOLS  # noqa: F401

_DATA_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "lessons.json")


def _load_lessons() -> list[dict]:
    with open(_DATA_PATH, encoding="utf-8") as f:
        return json.load(f)


def _tokenize(text: str) -> set[str]:
    return set(re.findall(r"[a-zA-Z0-9À-ỹ/_-]+", text.lower()))


@tool
def search_lesson(query: str) -> list:
    """Tra cứu các đoạn bài giảng khớp với câu hỏi của học viên.
    Input: câu hỏi (str). Output: danh sách tối đa 3 đoạn {"code", "title", "text"}. Không tác động ra ngoài."""
    q_tokens = _tokenize(query)
    if not q_tokens:
        return []

    day_nums = {f"DAY{int(n):02d}-" for n in re.findall(r"\b(?:bài|ngày|day|d)\s*0?(\d{1,2})\b", query.lower())}

    scored = []
    items = _load_lessons()
    if day_nums:
        day_matches = [it for it in items if any(it["code"].upper().startswith(p) for p in day_nums)]
        if day_matches:
            items = day_matches

    for item in items:
        haystack = f"{item['code']} {item['title']} {item['text']}"
        h_tokens = _tokenize(haystack)
        overlap = len(q_tokens & h_tokens)
        if day_nums and any(item["code"].upper().startswith(p) for p in day_nums):
            overlap += 5
        if overlap >= 2 or item["code"].lower() in query.lower():
            scored.append((overlap, item))

    scored.sort(key=lambda x: x[0], reverse=True)
    return [
        {
            "code": item["code"],
            "title": item["title"],
            "text": item["text"],
            "day": item.get("day", ""),
            "timestamp": item.get("timestamp", ""),
        }
        for _, item in scored[:3]
    ]
