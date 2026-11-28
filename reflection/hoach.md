# Reflection — Vũ Mạnh Hoạch

1. **Vai trò + phần mình làm:**
   - Vai trò: Thành viên nhóm GCD (L3A).
   - Phần việc chính: Chịu trách nhiệm hoàn thiện Data card (`data/DATA_CARD.md`), Metric spec (`eval/metric_spec.yaml`), thiết lập cấu hình và chạy mô phỏng chi phí thực tế 50 phiên (`cost/personas.yaml`, `cost/simulate-1.csv`, `cost/cost-estimate.md`), xây dựng dàn bài và xuất file slide thuyết trình chính thức (`slides/outline.md`, `demo-slides.pdf`).

2. **AI hỗ trợ mình thế nào:**
   - Hỗ trợ xây dựng cấu hình 3 nhóm persona bám sát số liệu đào dữ liệu thật từ `evidence/data-mining.md`.
   - Hỗ trợ kiểm thử cú pháp YAML, tự động chạy lệnh mô phỏng 50 phiên và tính toán bảng quy đổi chi phí sang VNĐ.
   - Hỗ trợ dàn trang HTML/CSS và xuất tự động ra file slide thuyết trình `demo-slides.pdf` 8 trang chuẩn khổ A4 Landscape.
   - Chỗ phải sửa: Cần tinh chỉnh lại `MODEL_NAME` sang `gemini-flash-lite-latest` để tương thích với tài khoản Google AI Studio mới và cập nhật bảng giá chính thức để khớp với mô hình tính chi phí của BTC.

3. **Một câu thử trượt của nhóm và mình học được gì từ nó:**
   - Câu thử trượt đáng nhớ: Câu `T05` (Rate limit trả mã HTTP nào và cost guard trả mã nào?) ở Lượt 1. Model giải thích đúng mã 429 và 402 nhưng lại bọc câu trả lời trong chuỗi JSON và quên gắn thẻ trích dẫn `[DAY14-05]`, dẫn đến việc bộ kiểm tra regex không tìm thấy mã đoạn và tự động chuyển sang nhánh từ chối.
   - Bài học: Trong kiến trúc AI agent thực tế, không thể phụ thuộc hoàn toàn vào việc model luôn tuân thủ format 100%. Cần phải có lớp guardrail hậu xử lý (fallback) để bóc tách vỏ JSON và tự động kiểm tra/bổ sung mã đoạn từ kết quả tra cứu, giúp hệ thống hoạt động ổn định và đạt điểm tuyệt đối 20/20 ở Lượt 2.
