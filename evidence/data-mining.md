# Đào dữ liệu `data/preclass/` (Track A — BTC cấp)

## 1. Phạm vi & Cách đếm (tái lập được)
- **Nguồn:** `data/preclass/` (`chat.csv`, `answers.csv`, `events.csv`) từ 05/11/2026 đến 25/11/2026 (Day01 → Day13).
- **Mẫu số học viên hoạt động:** `436` tài khoản có phát sinh event trong `events.csv` (trên tổng `721` tài khoản trong `learners.csv`).
- **Mẫu số lượt chat:** `1.260` dòng trong `chat.csv` (`1.223` dòng đã chấm `da_cham` trong `answers.csv`).
- **Định nghĩa các chỉ số đếm:**
  1. Tỷ lệ học viên dùng trợ giảng AI: số `hv` duy nhất trong `chat.csv` / `436` học viên hoạt động.
  2. Tỷ lệ lượt hỏi lặp lại nhiều lần trên cùng 1 video: lọc `transcript` có giá trị, nhóm theo cặp `(hv, transcript)` có `count >= 3`, tính tổng số lượt chat thuộc nhóm này / `1.260`.
  3. Tỷ lệ câu hỏi ngắn dễ mơ hồ: `do_dai_cau_hoi < 15` ký tự / `1.260`.
  4. Tỷ lệ câu chat không bám bài: `nguon == 'chat'` & `trang_thai_cham == 'da_cham'` & `rubric_bam_bai == 0` / `1.223`.
  5. Tỷ lệ chat buổi tối (18:00–23:59 giờ VN = `asked_at + 7h`) / `1.260`.

## 2. Kết quả đếm được

| Chỉ số | Kết quả (`x/N`) | Tỷ lệ |
|---|---|---:|
| Học viên hoạt động có nhắn hỏi AI | `145 / 436` | **33.3%** |
| Lượt nhắn tới `teaching_assistant` | `1.153 / 1.260` | **91.5%** |
| Cặp `(học viên, video)` hỏi ≥ 3 lần | `192 / 516` | **37.2%** |
| Số lượt chat nằm trong chuỗi hỏi ≥ 3 lần/video | `831 / 1.260` | **66.0%** |
| Câu hỏi ngắn (`< 15` ký tự, dễ mơ hồ) | `138 / 1.260` | **11.0%** |
| Câu hỏi siêu ngắn (`<= 5` ký tự) | `45 / 1.260` | **3.6%** |
| Câu chat đã chấm có `rubric_bam_bai = 0` | `261 / 1.223` | **21.3%** |
| Lượt chat vào buổi tối (`18:00–23:59` VN) | `323 / 1.260` | **25.6%** |

- Trung bình độ dài câu hỏi: `66.9` ký tự · Trung bình độ dài câu AI trả lời: `368.2` ký tự (`77/1.260` = `6.1%` trả lời dài > 600 ký tự).

## 3. Ví dụ thực tế đã ẩn danh (6 dòng từ `chat.csv`)
1. `C00983` (`L0213`, `video_question`, `Day01/d01-r1-v05.txt`): hỏi 29 ký tự, AI trả lời 182 ký tự (`12:56 UTC` = `19:56 VN`).
2. `C00581` (`L0424`, `video_question`, `Day01/d01-r1-v02.txt`): hỏi 82 ký tự lúc `20:55 VN`, AI trả lời 388 ký tự.
3. `C00499` (`L0424`, `video_question`, `Day01/d01-r1-v02.txt`): hỏi tiếp 183 ký tự lúc `20:56 VN` (sau 1 phút), AI trả lời 401 ký tự.
4. `C01138` (`L0424`, `video_question`, `Day01/d01-r1-v02.txt`): hỏi tiếp 154 ký tự lúc `20:57 VN`, AI trả lời 431 ký tự.
5. `C01085` (`L0424`, `video_question`, `Day01/d01-r1-v02.txt`): hỏi tiếp 37 ký tự lúc `20:58 VN`, AI trả lời 379 ký tự.
6. `C01122` (`L0424`, `video_question`, `Day01/d01-r1-v02.txt`): hỏi lần thứ 5 trong 5 phút (`21:00 VN`), 42 ký tự, AI trả lời 366 ký tự.

## 4. Giới hạn của dữ liệu
- Bộ dữ liệu chỉ lưu độ dài ký tự (`do_dai_cau_hoi`, `do_dai_tra_loi`), **không** lưu nội dung chữ câu hỏi/trả lời để bảo vệ danh tính; vì vậy cần phỏng vấn thêm ≥3 học viên L3A ngoài nhóm để biết lý do cụ thể đằng sau việc phải hỏi lặp lại nhiều lần.

## 5. Quan sát trực tiếp giao diện `preclass-online.com` (27/11/2026)
- **Quy mô chương trình:** Phase 1 gồm **15 ngày (`D01`–`D15`)** với tổng cộng **130 phần** (`0/130 phần đã hoàn thành`).
- **Kiểm tra mẫu 4 ngày (`D01`, `D07`, `D09`, `D14`):**
  - `D01`: `8 phần` (5 `Bài giảng slide`, 2 `Mini lab`, 1 `Ôn tập cuối ngày`).
  - `D07`, `D09`, `D14`: mỗi ngày `9 phần` (6 `Bài giảng slide`, 2 `Mini lab`, 1 `Ôn tập cuối ngày`).
- **Kết quả kiểm tra UI trên `4/4` ngày (`D01`, `D07`, `D09`, `D14`):**
  - Khung `Trao đổi` chỉ ghi *"Câu trả lời được grounding theo nội dung buổi học"*, **0/4 ngày** hiển thị thẻ mã đoạn hoặc link trích dẫn bấm được.
  - Tab `Sổ hiểu bài` (nơi có mốc giờ `Nghe lại từ MM:SS`) bị **ẩn trên cả 4/4 ngày** khi học viên chuyển sang `Mini lab` hoặc `Ôn tập cuối ngày`.
  - `Bài giảng slide` ở cả **4/4 ngày** không có khung transcript đánh mã đoạn để tìm nhanh bằng chữ.
