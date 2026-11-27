# Khai báo dùng AI

README của nhóm có mục "Dùng AI vào việc gì" (2–3 dòng, bắt buộc). Ghi chi tiết vào bảng dưới đây.

> Luật của đề: dùng AI để làm bài thoải mái, nhưng **ai không giải thích được phần có tên mình thì phần đó nhận 0 điểm**. Khai thiếu không bị trừ; giấu mới bị.

| Việc | Công cụ AI | AI làm gì | Người kiểm/sửa gì | Ai phụ trách |
|---|---|---|---|---|
| Code bản chạy thử | Claude Code | Viết nháp `codebase/agent.py` (workflow 4 bước), `tools.py` (`search_lesson`, `get_segment`), nhánh chế độ giả trong `ai.py`; chạy thử 8 câu tay + 12 câu thử | __ đọc lại từng bước [1]–[4], chạy `python run.py` | Nguyễn Văn Tùng |
| Prompt / thiết kế lời gọi mô hình | Claude Code | Viết nháp `SYSTEM` prompt và giao thức nhãn TRA_LOI / HOI_LAI / KHONG_CO | __ | Nguyễn Văn Tùng |
| Đào data (viết script đếm, gợi ý nhãn) | Claude Code | Viết `evidence/count.py`, chạy trên `data/preclass`, nháp `evidence/data-mining.md`; phát hiện và sửa lỗi nối mã video | Kiểm tay __ dòng, khớp __ | Nguyễn Đức Minh |
| Rà câu hỏi phỏng vấn / khảo sát | | Chỉ rà câu dẫn dắt | | |
| Viết câu thử (benchmark) | Claude Code | Viết nháp 12 câu B01–B12 (`source = tu_viet`), 4 metric, chuẩn "đạt" §7 | Mỗi câu thử có `source`; câu thử AI viết được ghi rõ · nhóm duyệt ngưỡng trước 19:30 | Vũ Mạnh Hoạch |
| Sinh data `synthetic` (nếu có) | Claude Code | Viết 18 đoạn bài `data/lessons/segments.json` theo tên bài pre-class (viết tay, không có seed) | Kiểm tay __/18 đoạn với bài gốc | Nguyễn Văn Tùng |
| Chấm cột `pass` bằng LLM (nếu có) | | | Kiểm tra thủ công __ câu thử, khớp __/__ | |
| Slide, văn bản | Claude Code | Nháp `spec.md` §3, §4, §5, §10, canvas dòng 4 + "đã đổi gì", README, `data/DATA_CARD.md`, `eval/README.md` | __ đọc lại, sửa câu chữ | Đỗ Đức Duẩn |

**Không dùng AI để:** tạo người được phỏng vấn, trích dẫn, câu trả lời khảo sát; sửa kết quả các lượt đã chạy (`eval/run-*.csv`, `cost/simulate-*.csv`, `traces/`).
