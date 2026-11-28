# Reflection — Nguyễn Đức Minh

> Làm ở guide bước 5.3. Mỗi người một file: chép file này thành `reflection/<ten-khong-dau>.md` (viết thường, không dấu). Hạn: **23:59 Thứ Bảy 28/11**. Mỗi câu 3–6 dòng.

# Reflection — Nguyễn Đức Minh

1. Vai trò + phần mình làm (trỏ tới file / commit): Mình phụ trách chạy và tổng hợp kết quả đánh giá CP3 của nhóm GCD (L3A). Mình cấu hình OpenAI, chạy `python run.py eval` trên bộ 20 câu thử và kiểm tra lại kết quả bằng lệnh `score`. Lượt 1 đạt 16/20 câu (80%). Mình đưa [kết quả đã chấm](../eval/run-1.csv), [báo cáo đánh giá](../eval/report.md) và [trace lượt 1](../traces/run-1.jsonl) lên GitHub trong [commit `0f307d6`](https://github.com/Nguyenvantung04/K5-Day15-L3A-GCD/commit/0f307d6).

2. AI hỗ trợ mình thế nào (việc gì, công cụ gì, chỗ nào phải sửa lại output AI): Mình dùng ChatGPT để tìm nguyên nhân ứng dụng vẫn chạy ở chế độ `fake` và hỗ trợ đối chiếu phản hồi với `pass_criterion`. Mình phát hiện hai dòng cấu hình model trong `.env` còn trống, điền lại rồi chạy thử để xác nhận có token thực. Khi chấm T19, mình ghi `pass=0` vì phản hồi chỉ hỏi lại chung chung, trong khi tiêu chí yêu cầu nói rõ tài liệu thiếu thông tin về SMTP.

3. Một câu thử trượt của nhóm và mình học được gì từ nó: Ở lượt 1, câu T03 hỏi vì sao `docker stop` có thể làm mất request hoặc chờ 10 giây mới tắt. Tài liệu có đoạn `[DAY14-03]` giải thích SIGTERM và PID 1, nhưng trợ giảng lại báo không tìm thấy nội dung. Mình học được rằng khi gặp lỗi này, cần xem trace để xác định đoạn nguồn có được truy xuất hay không, rồi kiểm tra phản hồi của model và bước kiểm mã trích dẫn trước khi chọn chỗ sửa.
