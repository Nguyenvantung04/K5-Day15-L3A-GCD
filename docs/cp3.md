# CP3 · Trợ giảng Pre-class GCD

## Kiểm tra đã thực hiện

- Đếm lại bằng chứng từ bộ dữ liệu BTC qua `evidence/recount_preclass.py`.
- `python run.py check` qua 20 câu, gồm 9 thường, 8 khó, 3 từ chối. Công cụ đếm 7/20 theo nhãn nguồn, trong đó 4 câu dựng từ metadata thật, theo mô tả tại data card.
- Đã chạy toàn bộ khung eval 20 câu và simulate thử 10 phiên với model giả. Các kết quả thử này không tính vào điểm CP3.
- Giữ nguyên 12 câu CP2, 3 metric và chuẩn đạt tại `spec.md` §7.

## Chạy lượt thật

Chép `.env.example` thành `.env` trong repo. Điền `MODEL_PROVIDER` bằng `gemini`, `groq` hoặc `openai`, `MODEL_NAME` bằng mã model tài khoản đang dùng và `API_KEY` bằng key của nhóm. Không đưa file `.env` vào commit.

```powershell
python run.py check
python run.py eval --try
python run.py eval
```

Thấy token thực ở lượt thử rồi chạy toàn bộ. Trong `eval/run-1.csv`, chấm từng dòng theo `pass_criterion` và metric spec đã chốt. Kiểm các mã đoạn thực sự chứng minh câu trả lời. Điền `pass` bằng 1 hoặc 0 và ghi lý do ở `ghi_chu`, sau đó chạy:

```powershell
python run.py score eval/run-1.csv
```

Lấy x/N và Run ID từ kết quả chấm. Kiểm chuẩn cứng riêng cho từng câu từ chối và ngoài bài.

## Clip 30 giây

Chạy `python run.py` sau khi cấu hình model thật. Quay màn hình khi gửi câu hỏi về multi-stage build, mở kết quả và chỉ ra thẻ `[DAY14-01]`. Nếu còn thời gian, gõ “lỗi” để minh họa nhánh hỏi lại. Kiểm link YouTube không công khai hoặc Drive qua cửa sổ ẩn danh trước khi nộp.

Hiện còn thiếu key/model thật, lượt 1 đã chấm và clip 30 giây. Chưa có ghi chép phỏng vấn để kiểm chéo bằng chứng.
