# Tổng hợp bằng chứng pain

- **Nguồn chính:** Đào `data/preclass/` (`1.260` lượt chat của `145/436` học viên hoạt động, 05/11–25/11/2026) kết hợp quan sát trực tiếp cấu trúc `130` phần (`D01`–`D15`) trên `preclass-online.com` — chi tiết trong `evidence/data-mining.md`.
- **Nguồn kiểm lại:** Đang tiến hành phỏng vấn ≥3 học viên L3A ngoài nhóm (`evidence/interviews/`).

## Các con số chính
1. **33.3% (145/436)** học viên hoạt động sử dụng trợ giảng AI, tổng cộng **1.260 lượt chat** (`91.5%` hỏi `teaching_assistant`).
2. **66.0% (831/1.260)** lượt chat rơi vào **192/516 (37.2%)** cặp học viên–video có lượt hỏi lặp **≥ 3 lần** trên cùng một bài/video (ví dụ `L0424` hỏi 5 lần liên tiếp trong 5 phút từ `20:55` đến `21:00 VN`).
3. **11.0% (138/1.260)** câu hỏi có độ dài `< 15` ký tự (dễ mơ hồ) và **21.3% (261/1.223)** câu chat được chấm có `rubric_bam_bai = 0` (không bám vào nội dung bài).
4. **25.6% (323/1.260)** lượt chat diễn ra vào buổi tối (`18:00–23:59 VN`).

## Kết luận đối chiếu giả thuyết (`evidence/hypothesis.md`)
- Giả thuyết ban đầu **được xác nhận bằng số liệu hành vi**: tỷ lệ học viên dùng chat đạt `33.3%` và `66.0%` lượt hỏi là chuỗi hỏi đi hỏi lại ≥3 lần trên cùng video, kèm `21.3%` lượt chat không bám bài và `11.0%` câu hỏi quá ngắn. Điều này cho thấy nhu cầu rõ rệt cho một trợ giảng biết hỏi lại khi câu hỏi ngắn/mơ hồ và trả lời bám sát mã đoạn bài giảng.

### Kiểm tra lại tại CP3

Chạy `python evidence/recount_preclass.py <đường-dẫn-tới-data/preclass>` trên dữ liệu BTC. Khi đếm cặp học viên–video, loại một lượt `session_question` có trường `transcript` rỗng. Mẫu số tổng lượt chat vẫn là 1.260. Sáu ví dụ metadata nguyên bản đã ẩn danh nằm ở `evidence/data-mining.md` §3.

Log cho biết tần suất và điểm rubric, không ghi lời chat hay lý do học viên hỏi nhiều lần. Vì vậy chỉ số 831/1.260 cho biết có nhiều lượt trong cùng cặp học viên–video. Chưa có dữ liệu phỏng vấn để kiểm lại nguyên nhân.
