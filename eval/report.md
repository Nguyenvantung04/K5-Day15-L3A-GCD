# Báo cáo đánh giá — lượt 1 → một cải tiến → lượt 2

> Điền ở guide bước 4.1. Lượt 1 trước **CP3 10:00 Thứ Bảy 28/11**, lượt 2 trước **CP4 14:30 Thứ Bảy 28/11**, cùng bộ câu thử, cùng cách chấm. Chấm ở rubric R5.
> Số lấy từ `python run.py score eval/run-1.csv` (và `run-2.csv`) sau khi điền cột `pass`. **Kết quả thấp ghi thật vẫn đủ điểm.**
> Không được: sửa chuẩn "đạt", bỏ câu thử trượt, sửa `expected` cho khớp output, sửa kết quả lượt đã chạy.

## 1. Kết quả

| Lượt | Run ID | Đạt / tổng | % | thuong | kho | tu_choi | So với chuẩn "đạt" |
|---|---|---|---|---|---|---|---|
| 1 | `run-1@20261127-192605` | 16/20 | 80% | 7/9 | 6/8 | 3/3 | Chạm ngưỡng tổng. T19 chưa đạt tiêu chí ngoài bài. |
| 2 | | __/__ | | __/__ | __/__ | __/__ | đạt / chưa |

Model lượt 1: `gpt-4o-mini-2024-07-18`. Lỗi kỹ thuật: 0/20.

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

- Nhắm vào nhóm lỗi: __ — vì sao là nhóm **đau nhất với người dùng**: __
- Đã sửa gì (có thể vài thay đổi cùng nhắm nhóm lỗi đó): __
- Kết quả: nhóm lỗi đó __/__ → __/__ · tổng __% → __%
- Câu nào **tệ đi** sau khi sửa: __

## 4. Còn lại

- Lỗi chưa sửa + nguy hiểm thế nào: __
- Nếu có thêm 1 tuần: __
