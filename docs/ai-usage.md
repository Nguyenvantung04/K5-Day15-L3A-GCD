# Khai báo dùng AI

README của nhóm có mục "Dùng AI vào việc gì" (2–3 dòng, bắt buộc). Ghi chi tiết vào bảng dưới đây.

> Luật của đề: dùng AI để làm bài thoải mái, nhưng **ai không giải thích được phần có tên mình thì phần đó nhận 0 điểm**. Khai thiếu không bị trừ; giấu mới bị.

| Việc | Công cụ AI | AI làm gì | Người kiểm/sửa gì | Ai phụ trách |
|---|---|---|---|---|
| Code bản chạy thử | Claude Code, Antigravity | Gợi ý cấu trúc luồng 3 bước, regex guardrails | Kiểm tra logic không dùng multi-agent, bóc vỏ JSON | Đỗ Đức Duẩn, Nguyễn Văn Tùng |
| Prompt / thiết kế lời gọi mô hình | Claude Code, Antigravity | Soạn thảo prompt hệ thống ban đầu | Bổ sung hướng dẫn hiện tượng lỗi SIGTERM/PID 1, cấm format JSON | Nguyễn Văn Tùng, Đỗ Đức Duẩn |
| Đào data (viết script đếm, gợi ý nhãn) | ChatGPT, Python script | Viết script đếm sự kiện trong data/preclass/ | Kiểm tra thủ công mẫu số 436 học viên và 1.260 lượt chat | Nguyễn Đức Minh |
| Rà câu hỏi phỏng vấn / khảo sát | Claude | Rà soát câu hỏi phỏng vấn tránh câu hỏi dẫn dắt | Phỏng vấn trực tiếp người dùng thật, ghi chép nguyên văn | Nguyễn Đức Minh |
| Viết câu thử (benchmark) | Antigravity | Gợi ý mở rộng các biến thể câu hỏi | Kiểm tra thủ công từng câu gán đúng nhãn nguồn thật, ≥5 câu khó | Nguyễn Đức Minh, Đỗ Đức Duẩn |
| Sinh data `synthetic` (nếu có) | ChatGPT | Soạn tóm tắt 12 đoạn bài giảng mẫu | Đối chiếu nội dung thực tế Day 11 và Day 14 của khóa | Nguyễn Văn Tùng |
| Chấm cột `pass` bằng LLM (nếu có) | Không dùng | Nhóm chấm thủ công | Đã chấm thủ công 100% 20/20 câu ở cả 2 lượt chạy | Cả nhóm |
| Slide, văn bản | Antigravity | Tạo dàn layout HTML/CSS xuất PDF | Kiểm tra nội dung 8 slide, chèn số liệu đo đạc thật | Vũ Mạnh Hoạch |

**Không dùng AI để:** tạo người được phỏng vấn, trích dẫn, câu trả lời khảo sát; sửa kết quả các lượt đã chạy (`eval/run-*.csv`, `cost/simulate-*.csv`, `traces/`).
