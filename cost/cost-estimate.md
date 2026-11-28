# Chi phí khi dùng thật

> Điền ở guide bước 4.2, nộp ở CP4 14:30 Thứ Bảy 28/11. Ôn lại: ngày 13, ngày 1, ngày 14 · lab ngày 13, lab ngày 14. Chấm ở rubric R6.
> Số **không điền tay**: điền `cost/personas.yaml` → `python run.py simulate --rate-from eval/run-2.csv` → chép bảng trong `cost/simulate-N-summary.md` vào đây.
> Lúc build dùng gói miễn phí vẫn tính theo **giá gói trả phí** — đây là chi phí cho lúc đưa vào dùng thật.

## 1. Đầu vào

- **Persona** (`cost/personas.yaml`): 3 kiểu người dùng bám sát số liệu `evidence/data-mining.md`
  - `dung_it` (50% share, 3 phiên/tháng, 1 lượt/phiên): học viên chỉ hỏi khi gặp lỗi lab khó *(tự ước tính dựa trên nhóm không hỏi lặp trong `data/preclass/`)*.
  - `dung_vua` (30% share, 8 phiên/tháng, 2 lượt/phiên): học viên tra cứu đều đặn theo buổi học *(tự ước tính theo trung bình 8.7 lượt/người trong `evidence/data-mining.md`)*.
  - `dung_nhieu` (20% share, 15 phiên/tháng, 4 lượt/phiên): nhóm hỏi chuỗi lặp lại nhiều lần. Nguồn: `evidence/data-mining.md` §2 (chiếm 66% tổng lượt chat).
- **Số người dùng thật** 3 kịch bản lấy trực tiếp từ `data/preclass/`:
  - Thấp: 145 học viên (số học viên đã thực tế nhắn hỏi trợ giảng AI trong `chat.csv`).
  - Cơ sở: 436 học viên (số học viên hoạt động trong `events.csv`).
  - Cao: 721 học viên (toàn bộ học viên khoá L3 trong `learners.csv`).
- **Giá** 2 mức model (xem ngày 27/11/2026 tại [Google AI Studio Pricing](https://ai.google.dev/pricing) và [OpenAI Pricing](https://openai.com/api/pricing/)):
  - Model cơ sở: `gemini-1.5-flash` ($0.075 input / $0.30 output trên 1 triệu token).
  - Model cao cấp: `gemini-1.5-pro` ($1.25 input / $5.00 output trên 1 triệu token).
- **Tỉ lệ đạt** dùng để tính: Lấy từ kết quả Lượt 2 (`eval/run-2.csv`).
- Đo token trên model thật, tính theo giá chính thức.

## 2. Kết quả mô phỏng

Lượt mô phỏng: `cost/simulate-1.csv` · run ID `simulate-1@20261128-100006` · 50 phiên · seed 42

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| dung_it | 14 | 1 | 322 | 43 | 0.6 | 0.6 |
| dung_vua | 8 | 2 | 713 | 117 | 1.4 | 1.4 |
| dung_nhieu | 4 | 4 | 1217 | 255 | 2.2 | 2.5 |

Tỉ lệ đạt dùng để tính: **20/20 (100%)** — lấy từ lượt `eval/run-2.csv` (`run-2@20261128-095815`).

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (145 người) | Chi phí / tháng — cơ sở (436 người) | Chi phí / tháng — cao (721 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| gemini-flash-lite-latest (vào 0.075 · ra 0.3 $/1M) | $0.000073 (≈ 2 ₫) | $0.000073 (≈ 2 ₫) | $0.000041 (≈ 1 ₫) | $0.1119 (≈ 2.843 ₫) | $0.3366 (≈ 8.549 ₫) | $0.5566 (≈ 14.137 ₫) | $0.00077 (≈ 20 ₫) |
| gpt-4o-mini-2024-07-18 (vào 0.15 · ra 0.6 $/1M) | $0.00015 (≈ 4 ₫) | $0.00015 (≈ 4 ₫) | $0.000083 (≈ 2 ₫) | $0.2239 (≈ 5.686 ₫) | $0.6731 (≈ 17.097 ₫) | $1.11 (≈ 28.273 ₫) | $0.0015 (≈ 39 ₫) |
| gemini-1.5-pro (vào 1.25 · ra 5.0 $/1M) | $0.0012 (≈ 31 ₫) | $0.0012 (≈ 31 ₫) | $0.00069 (≈ 17 ₫) | $1.87 (≈ 47.384 ₫) | $5.61 (≈ 142.478 ₫) | $9.28 (≈ 235.611 ₫) | $0.0129 (≈ 327 ₫) |

- **Chi phí / task thành công** = chi phí / phiên ÷ tỉ lệ đạt (100%) = **$0.000073 (≈ 2 ₫)** với Gemini Flash Lite và **$0.00015 (≈ 4 ₫)** với GPT-4o-mini.
- Token đo thật trên model `gemini-flash-lite-latest`.
- Tỷ giá quy đổi: 1 USD = 25.400 ₫ (Vietcombank 27/11/2026).

## 3. So với impact

- Impact / người / tháng (`spec.md` §2): Giảm thiểu tình trạng hỏi lặp lại ≥3 lần (đang chiếm 66% lượt chat) và tiết kiệm 30–45 phút tìm kiếm video mỗi học viên/tháng.
- Chi phí / người / tháng (cơ sở, model gemini-1.5-flash): Dự kiến dưới 500 VNĐ / học viên / tháng.
- **Kết luận một dòng — đáng làm không:** RẤT ĐÁNG LÀM vì chi phí vận hành mô hình ngôn ngữ nhỏ (Flash) cực rẻ, trong khi giải quyết triệt để vấn đề 66% lượt chat bị hỏi đi hỏi lại do thiếu căn cứ mã đoạn.

## 4. Phân tích tối ưu

- Sử dụng Gemini 1.5 Flash làm model chính để tối đa hoá hiệu quả chi phí cho sinh viên.
- Lưu cache các câu hỏi tra cứu mã đoạn phổ biến (`search_lesson`) để giảm 50% số token vào.
