"""Đếm bằng chứng pain từ data/preclass (data BTC cấp, KHÔNG commit vào repo nhóm).

Chạy:  python evidence/count.py <đường-dẫn-tới-data/preclass>
       vd: python evidence/count.py "../../K5-Day15-L3A-GCD/data/preclass"
Chỉ in số đã tổng hợp + vài mã dòng ví dụ (mã đã ẩn danh). Chỉ dùng thư viện chuẩn.
Cách đếm ghi ở evidence/data-mining.md mục 1.
"""
import collections
import csv
import json
import os
import sys
from datetime import datetime, timedelta

SEEK_WINDOW_S = 120   # tua video trong 120 giây sau khi trợ giảng trả lời = có dấu hiệu đi tìm lại đoạn
SHORT_Q = 15          # câu hỏi ≤ 15 ký tự = rất ngắn, dễ mơ hồ


def rows(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        yield from csv.DictReader(f)


def ts(s):
    return datetime.fromisoformat(s)


def vkey(v):
    """Chuẩn hoá mã video: events ghi 'd01-r1-v05' ở video_seeked nhưng 'Day01/d01-r1-v05.txt' ở agent_replied."""
    return os.path.splitext(os.path.basename(v or ""))[0]


def pct(x, n):
    return "%d/%d (%.1f%%)" % (x, n, 100.0 * x / n) if n else "%d/0" % x


def main(d):
    # ---- chat.csv: câu hỏi trợ giảng dưới video
    chats = [r for r in rows(os.path.join(d, "chat.csv"))
             if r["channel"] == "video_question" and r["agent_id"] == "teaching_assistant"]
    chat_ids = {r["id"] for r in chats}
    n = len(chats)
    askers = {r["hv"] for r in chats}
    active = 436  # README data: số người có hoạt động
    lens = sorted(int(r["do_dai_cau_hoi"] or 0) for r in chats)
    short = sum(1 for x in lens if x <= SHORT_Q)
    evening = sum(1 for r in chats if 18 <= (ts(r["asked_at"]) + timedelta(hours=7)).hour <= 23)
    per_hv = collections.Counter(r["hv"] for r in chats)

    print("== A. Ai hỏi, hỏi lúc nào (chat.csv, channel=video_question, agent=teaching_assistant)")
    print("Số câu hỏi trợ giảng dưới video:", n)
    print("Người hỏi ≥1 câu / người có hoạt động:", pct(len(askers), active))
    print("Người hỏi ≥3 câu / người đã hỏi:", pct(sum(1 for v in per_hv.values() if v >= 3), len(askers)))
    print("Câu hỏi gửi 18:00–23:59 giờ VN:", pct(evening, n))
    print("Câu hỏi ≤ %d ký tự:" % SHORT_Q, pct(short, n), "· trung vị độ dài:", lens[n // 2] if n else "-")

    # ---- events.csv: agent_replied (thiếu ngữ cảnh, mốc trích dẫn) + tua video sau khi được trả lời
    replied = {}
    seeks = collections.defaultdict(list)  # (hv, video) -> [(thời điểm tua, by)]
    ask_counts = []
    for r in rows(os.path.join(d, "events.csv")):
        t = r["type"]
        if t == "agent_replied" and r["ref_id"] in chat_ids:
            replied[r["ref_id"]] = (r["hv"], vkey(r["video"]), ts(r["occurred_at"]), json.loads(r["data"] or "{}"))
        elif t == "video_seeked":
            by = json.loads(r["data"] or "{}").get("by")
            seeks[(r["hv"], vkey(r["video"]))].append((ts(r["occurred_at"]), by))
        elif t == "chat_sent" and r["ref_id"] in chat_ids:
            ac = json.loads(r["data"] or "{}").get("ask_count")
            if ac is not None:
                ask_counts.append(int(ac))

    print("\n== B. Trợ giảng trả lời thế nào (events.csv, type=agent_replied)")
    m = len(replied)
    missing = [k for k, v in replied.items() if v[3].get("missing_context") is True]
    print("missing_context = true:", pct(len(missing), m), "· ví dụ:", ", ".join(sorted(missing)[:5]))
    has_key = [k for k, v in replied.items() if "moc_trich_dan" in v[3]]
    no_cite = [k for k in has_key if not replied[k][3].get("moc_trich_dan")]
    print("Trong các lượt có ghi trường moc_trich_dan: không dẫn mốc giây nào:", pct(len(no_cite), len(has_key)),
          "· ví dụ:", ", ".join(sorted(no_cite)[:5]))
    for key in ("verdict", "reply_kind"):
        c = collections.Counter(str(v[3].get(key)) for v in replied.values() if key in v[3])
        if c:
            print("Phân bố %s:" % key, dict(c.most_common()))

    print("\n== C. Sau khi được trả lời, học viên có tua video đi tìm lại không")
    for label, kinds in (("tua bằng thanh video (by=player)", {"player"}), ("bấm link mốc giây (by=link)", {"link"})):
        followed = []
        for k, (hv, video, t0, _) in replied.items():
            if any(t0 <= s <= t0 + timedelta(seconds=SEEK_WINDOW_S) and by in kinds
                   for s, by in seeks.get((hv, video), [])):
                followed.append(k)
        print("Lượt trả lời có %s cùng video trong %ds sau đó:" % (label, SEEK_WINDOW_S), pct(len(followed), m),
              "· ví dụ:", ", ".join(sorted(followed)[:5]))
    print("Tổng lượt tua bằng link mốc giây (mọi lúc):",
          sum(1 for v in seeks.values() for _, by in v if by == "link"))
    if ask_counts:
        print("chat_sent có ask_count ≥ 2 (hỏi lại cùng câu):", pct(sum(1 for a in ask_counts if a >= 2), len(ask_counts)))

    # ---- answers.csv: giám khảo AI chấm câu học viên nhắn
    graded = [r for r in rows(os.path.join(d, "answers.csv"))
              if r["nguon"] == "chat" and r["trang_thai_cham"] == "da_cham" and r["ref"] in chat_ids]
    print("\n== D. Câu hỏi bám bài tới đâu (answers.csv, nguon=chat, da_cham)")
    g = len(graded)
    c = collections.Counter(r["rubric_bam_bai"] for r in graded)
    print("rubric_bam_bai:", {k: pct(v, g) for k, v in sorted(c.items())})


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    for s in (sys.stdout,):
        try:
            s.reconfigure(encoding="utf-8")
        except Exception:
            pass
    main(sys.argv[1])
