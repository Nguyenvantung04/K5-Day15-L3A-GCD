"""Công cụ của bài toán — trợ giảng pre-class trả lời có căn cứ theo mã đoạn (spec.md §4).

Hai công cụ, cả hai CHỈ ĐỌC (không gửi tin, không sửa dữ liệu, không chấm điểm):
    search_lesson(query) -> các đoạn bài liên quan nhất, kèm mã đoạn và điểm khớp
    get_segment(code)    -> một đoạn theo mã (để kiểm mã model trích có thật không)
Dữ liệu: data/lessons/segments.json (mô tả ở data/DATA_CARD.md).

Tra cứu hiện là so khớp từ khoá (bỏ dấu, bỏ từ dừng) — đủ cho khung CP2.
Trước CP3 có thể thay bằng embedding mà không đổi hợp đồng input/output.
"""
import json
import os
import re
import unicodedata

from tracing import tool, TOOLS  # noqa: F401

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEGMENTS_PATH = os.path.join(ROOT, "data", "lessons", "segments.json")

MIN_SCORE = 2  # dưới ngưỡng này coi như "không có trong bài" (G10: không chắc thì không trả lời bừa)

STOPWORDS = set("""
la gi the nao sao vi tai cho voi va hay hoac cua co khong duoc mot cac nhung nay do kia
em minh toi ban anh chi a oi nhe nha a ah thi ma de khi nao bao nhieu o trong ngoai len xuong
lam the nao giai thich giup hoi bai hoc phan doan nghia la kieu nhu what is how why the a an of to in
""".split())


def _fold(text: str) -> str:
    """Chữ thường, bỏ dấu tiếng Việt (đ → d) để so khớp không phụ thuộc gõ dấu."""
    text = unicodedata.normalize("NFD", text.lower().replace("đ", "d"))
    return "".join(ch for ch in text if unicodedata.category(ch) != "Mn")


def _tokens(text: str) -> list:
    return [t for t in re.findall(r"[a-z0-9]+", _fold(text)) if len(t) >= 2 and t not in STOPWORDS]


_CACHE = None


def _load() -> list:
    global _CACHE
    if _CACHE is None:
        with open(SEGMENTS_PATH, encoding="utf-8") as f:
            _CACHE = json.load(f)["segments"]
    return _CACHE


@tool
def search_lesson(query: str, k: int = 3) -> list:
    """search_lesson · tra đoạn bài pre-class liên quan tới câu hỏi.
    Input: query (str) câu hỏi của học viên; k (int) số đoạn tối đa.
    Output: list {"code", "title", "text", "score"} sắp theo score giảm dần, chỉ gồm đoạn có score ≥ MIN_SCORE.
            List rỗng = không có căn cứ trong bài.
    Tác động ra ngoài: KHÔNG (chỉ đọc data/lessons/segments.json)."""
    q = set(_tokens(query))
    if not q:
        return []
    hits = []
    for seg in _load():
        title = set(_tokens(seg["title"]))
        body = set(_tokens(seg["text"]))
        score = len(q & body) + 2 * len(q & title)  # khớp tiêu đề nặng hơn
        if score >= MIN_SCORE:
            hits.append({"code": seg["code"], "title": seg["title"], "text": seg["text"], "score": score})
    hits.sort(key=lambda h: -h["score"])
    return hits[:k]


@tool
def get_segment(code: str) -> dict:
    """get_segment · lấy một đoạn bài theo mã.
    Input: code (str) mã đoạn, vd "D07-S01".
    Output: {"code", "lesson_id", "title", "text"} hoặc {} nếu mã không tồn tại.
    Tác động ra ngoài: KHÔNG."""
    for seg in _load():
        if seg["code"] == code:
            return dict(seg)
    return {}
