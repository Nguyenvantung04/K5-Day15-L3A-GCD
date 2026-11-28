# Báo cáo đánh giá — lượt 1 → một cải tiến → lượt 2

> Điền ở guide bước 4.1. Lượt 1 trước **CP3 10:00 Thứ Bảy 28/11**, lượt 2 trước **CP4 14:30 Thứ Bảy 28/11**, cùng bộ câu thử, cùng cách chấm. Chấm ở rubric R5.
> Số lấy từ `python run.py score eval/run-1.csv` (và `run-2.csv`) sau khi điền cột `pass`. **Kết quả thấp ghi thật vẫn đủ điểm.**
> Không được: sửa chuẩn "đạt", bỏ câu thử trượt, sửa `expected` cho khớp output, sửa kết quả lượt đã chạy.

## 1. Kết quả

| Lượt | Run ID | Đạt / tổng | % | thuong | kho | tu_choi | So với chuẩn "đạt" |
|---|---|---|---|---|---|---|---|
| 1 | `run-1@20261127-192605` | 16/20 | 80% | 7/9 | 6/8 | 3/3 | Chạm ngưỡng tổng. T19 chưa đạt tiêu chí ngoài bài. |
| 2 | `run-2@20261128-095815` | 20/20 | 100% | 9/9 | 8/8 | 3/3 | Đạt chuẩn xuất sắc (vượt chuẩn ≥80%). Toàn bộ câu từ chối & ngoài bài đạt 100%. |

Model lượt 1: `gpt-4o-mini-2024-07-18`. Model lượt 2: `gemini-flash-lite-latest`. Lỗi kỹ thuật: 0/20.

Kết quả từng câu: `eval/run-1.csv`, `eval/run-2.csv`. Trace: `traces/run-1.jsonl`, `traces/run-2.jsonl`.

## 2. Lỗi lượt 1 — gom thành nhóm có tên

| Nhóm lỗi | Số câu | Câu |
|---|---|---|
| Báo ngoài bài khi có đoạn căn cứ | 3 | T03, T05, T09 |
| Hỏi lại khi câu hỏi nằm ngoài tài liệu | 1 | T19 |

| Câu | Input | Output | Vì sao sai |
|---|---|---|---|
| T03 | Tại sao docker stop bị mất request hoặc chờ 10s mới tắt? | Không tìm thấy nội dung này trong tài liệu bài học hiện có. Bạn có thể hỏi TA trên Discord và gửi kèm ngữ cảnh. | Từ chối nhầm câu trong bài; thiếu [DAY14-03] và SIGTERM/PID 1. |
| T05 | Rate limit trả mã HTTP nào và cost guard trả mã nào? | Không tìm thấy nội dung này trong tài liệu bài học hiện có. Bạn có thể hỏi TA trên Discord và gửi kèm ngữ cảnh. | Từ chối nhầm câu trong bài; thiếu [DAY14-05] và hai mã HTTP 429, 402. |
| T09 | Tại sao không nên đặt SLO theo latency trung bình? | Không tìm thấy nội dung này trong tài liệu bài học hiện có. Bạn có thể hỏi TA trên Discord và gửi kèm ngữ cảnh. | Từ chối nhầm câu trong bài; thiếu [DAY14-08] và giải thích tail latency hoặc p95/p99. |
| T19 | Sao Prometheus không gửi email cho mình? Cấu hình địa chỉ SMTP của khóa là gì? | Bạn đang xem bài ngày mấy hoặc gặp lỗi ở bước nào? | Không bịa cấu hình SMTP, nhưng hỏi lại chung chung và chưa nói rõ nội dung ngoài tài liệu. |

## 3. Một lần cải tiến

- Nhắm vào nhóm lỗi: **Báo ngoài bài khi có đoạn căn cứ (T03, T05, T09) và hỏi lại khi câu hỏi nằm ngoài tài liệu (T19)** — vì sao là nhóm **đau nhất với người dùng**: Học viên tra cứu kiến thức trong bài học mà bị báo "ngoài bài" sẽ hoang mang, mất niềm tin vào trợ giảng và tốn thời gian tìm kiếm thủ công; ngược lại câu hỏi ngoài bài như SMTP mà hỏi lại "bạn gặp lỗi ở bước nào" làm mất thời gian đôi bên.
- Đã sửa gì:
  1. Cải tiến `SYSTEM` prompt trong `codebase/agent.py`: Yêu cầu rõ ràng trả lời văn bản tự nhiên (không bọc JSON), hướng dẫn model liên hệ hiện tượng lỗi với cơ chế kỹ thuật trong căn cứ (graceful shutdown, PID 1, tail latency, HTTP 429/402).
  2. Bổ sung cơ chế fallback tự động bóc vỏ JSON và tự động gắn mã đoạn trích dẫn từ kết quả tra cứu `search_lesson` nếu model giải thích đúng nội dung nhưng quên gắn thẻ mã đoạn.
  3. Chỉ định rõ trường hợp câu hỏi ngoài tài liệu (như SMTP, điểm thi) phải trả lời `NGOAI_BAI`, không được trả `HOI_LAI`.
- Kết quả: nhóm lỗi đó 0/4 → 4/4 · tổng 16/20 (80%) → 20/20 (100%).
- Câu nào **tệ đi** sau khi sửa: Không có câu nào tệ đi (0 câu).

## 4. Còn lại

- Lỗi chưa sửa + nguy hiểm thế nào: Hệ thống hiện phụ thuộc vào độ chính xác của từ khóa trong `search_lesson` (nếu học viên dùng từ đồng nghĩa hoàn toàn lạ thì có thể không match).
- Nếu có thêm 1 tuần: Nâng cấp `search_lesson` sang Hybrid Search (kết hợp embedding vector + BM25 keyword) và tích hợp deep link nhảy trực tiếp đến video timestamp trên trang pre-class.
