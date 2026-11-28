# Tóm tắt mô phỏng simulate-2@20261128-100823

Do `python run.py simulate` sinh ra — không sửa tay. Chép bảng sang `cost/cost-estimate.md`.

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| dung_it | 14 | 1 | 322 | 34 | 0.6 | 0.6 |
| dung_vua | 7 | 2 | 597 | 106 | 1.1 | 1.1 |
| dung_nhieu | 2 | 4 | 1040 | 172 | 2.0 | 2.0 |

Tỉ lệ đạt dùng để tính: 20/20 (100%) — lượt run-2@20261128-095815

- Tỉ lệ đạt lấy từ lượt nhóm chọn: eval/run-2.csv (--rate-from).

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (145 người) | Chi phí / tháng — cơ sở (436 người) | Chi phí / tháng — cao (721 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| gemini-flash-lite-latest (vào 0.075 · ra 0.3 $/1M) | $0.000055 (≈ 1 ₫) | $0.000055 (≈ 1 ₫) | $0.000035 (≈ 1 ₫) | $0.0905 (≈ 2.300 ₫) | $0.2722 (≈ 6.915 ₫) | $0.4502 (≈ 11.435 ₫) | $0.00062 (≈ 16 ₫) |
| gpt-4o-mini-2024-07-18 (vào 0.15 · ra 0.6 $/1M) | $0.00011 (≈ 3 ₫) | $0.00011 (≈ 3 ₫) | $0.000071 (≈ 2 ₫) | $0.1811 (≈ 4.599 ₫) | $0.5445 (≈ 13.829 ₫) | $0.9004 (≈ 22.869 ₫) | $0.0012 (≈ 32 ₫) |
| gemini-1.5-pro (vào 1.25 · ra 5.0 $/1M) | $0.00092 (≈ 23 ₫) | $0.00092 (≈ 23 ₫) | $0.00059 (≈ 15 ₫) | $1.51 (≈ 38.327 ₫) | $4.54 (≈ 115.246 ₫) | $7.50 (≈ 190.578 ₫) | $0.0104 (≈ 264 ₫) |

- Chi phí / task thành công = chi phí / phiên ÷ tỉ lệ đạt. Chi phí / câu hỏi đạt = chi phí / phiên ÷ số lượt hỏi trung bình mỗi phiên (1.6) ÷ tỉ lệ đạt — tỉ lệ đạt đo theo từng câu thử.
- Token đo trên model: gemini-flash-lite-latest. Giá tính theo từng model trong bảng — model khác bộ tách token thì số token thật có thể lệch; ghi rõ "đo trên model X, tính giá model Y" trong cost/cost-estimate.md.
- Phiên lỗi (không tính vào trung bình): 27/50.
- Tỷ giá: 1 USD = 25.400 ₫ (Tỷ giá bán ra Vietcombank ngày 27/11/2026).
