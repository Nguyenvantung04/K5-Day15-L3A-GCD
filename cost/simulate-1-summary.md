# Tóm tắt mô phỏng simulate-1@20261128-100006

Do `python run.py simulate` sinh ra — không sửa tay. Chép bảng sang `cost/cost-estimate.md`.

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| dung_it | 14 | 1 | 322 | 43 | 0.6 | 0.6 |
| dung_vua | 8 | 2 | 713 | 117 | 1.4 | 1.4 |
| dung_nhieu | 4 | 4 | 1217 | 255 | 2.2 | 2.5 |

Tỉ lệ đạt dùng để tính: 20/20 (100%) — lượt run-2@20261128-095815

- Tỉ lệ đạt lấy từ lượt nhóm chọn: eval/run-2.csv (--rate-from).

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (145 người) | Chi phí / tháng — cơ sở (436 người) | Chi phí / tháng — cao (721 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| gemini-flash-lite-latest (vào 0.075 · ra 0.3 $/1M) | $0.000073 (≈ 2 ₫) | $0.000073 (≈ 2 ₫) | $0.000041 (≈ 1 ₫) | $0.1119 (≈ 2.843 ₫) | $0.3366 (≈ 8.549 ₫) | $0.5566 (≈ 14.137 ₫) | $0.00077 (≈ 20 ₫) |
| gpt-4o-mini-2024-07-18 (vào 0.15 · ra 0.6 $/1M) | $0.00015 (≈ 4 ₫) | $0.00015 (≈ 4 ₫) | $0.000083 (≈ 2 ₫) | $0.2239 (≈ 5.686 ₫) | $0.6731 (≈ 17.097 ₫) | $1.11 (≈ 28.273 ₫) | $0.0015 (≈ 39 ₫) |
| gemini-1.5-pro (vào 1.25 · ra 5.0 $/1M) | $0.0012 (≈ 31 ₫) | $0.0012 (≈ 31 ₫) | $0.00069 (≈ 17 ₫) | $1.87 (≈ 47.384 ₫) | $5.61 (≈ 142.478 ₫) | $9.28 (≈ 235.611 ₫) | $0.0129 (≈ 327 ₫) |

- Chi phí / task thành công = chi phí / phiên ÷ tỉ lệ đạt. Chi phí / câu hỏi đạt = chi phí / phiên ÷ số lượt hỏi trung bình mỗi phiên (1.8) ÷ tỉ lệ đạt — tỉ lệ đạt đo theo từng câu thử.
- Token đo trên model: gemini-flash-lite-latest. Giá tính theo từng model trong bảng — model khác bộ tách token thì số token thật có thể lệch; ghi rõ "đo trên model X, tính giá model Y" trong cost/cost-estimate.md.
- Phiên lỗi (không tính vào trung bình): 24/50.
- Tỷ giá: 1 USD = 25.400 ₫ (Tỷ giá bán ra Vietcombank ngày 27/11/2026).
