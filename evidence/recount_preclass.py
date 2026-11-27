"""Tái lập các số liệu tổng hợp từ ba file BTC cấp, không xuất dữ liệu từng học viên."""
import argparse
from collections import Counter
import csv
from datetime import datetime, timedelta
from pathlib import Path


def rows(directory, filename):
    with (directory / filename).open(encoding="utf-8-sig", newline="") as file:
        yield from csv.DictReader(file)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("preclass", type=Path)
    args = parser.parse_args()
    chat = list(rows(args.preclass, "chat.csv"))
    active = {row["hv"] for row in rows(args.preclass, "events.csv") if row["hv"]}
    askers = {row["hv"] for row in chat}
    pairs = Counter((row["hv"], row["transcript"]) for row in chat if row["transcript"])
    repeat = [count for count in pairs.values() if count >= 3]
    graded = [
        row for row in rows(args.preclass, "answers.csv")
        if row["nguon"] == "chat" and row["trang_thai_cham"] == "da_cham"
    ]
    evening = sum(
        (datetime.fromisoformat(row["asked_at"]) + timedelta(hours=7)).hour >= 18
        for row in chat
    )
    figures = [
        ("Học viên có chat", len(askers), len(active)),
        ("Hỏi trợ giảng", sum(row["agent_id"] == "teaching_assistant" for row in chat), len(chat)),
        ("Cặp học viên–video có ≥3 lượt", len(repeat), len(pairs)),
        ("Lượt thuộc cặp có ≥3 lượt", sum(repeat), len(chat)),
        ("Câu ngắn <15 ký tự", sum(int(row["do_dai_cau_hoi"]) < 15 for row in chat), len(chat)),
        ("Câu ≤5 ký tự", sum(int(row["do_dai_cau_hoi"]) <= 5 for row in chat), len(chat)),
        ("Chat đã chấm có rubric_bam_bai = 0", sum(row["rubric_bam_bai"] == "0" for row in graded), len(graded)),
        ("Chat buổi tối (giờ Việt Nam)", evening, len(chat)),
    ]
    for label, count, total in figures:
        print(f"{label}: {count}/{total} ({count / total:.1%})")


if __name__ == "__main__":
    main()
