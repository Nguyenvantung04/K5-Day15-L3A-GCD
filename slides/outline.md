# Dàn slide → lấy số từ file nào

> Làm ở guide bước 5.1. Luật: **không có bằng chứng thì không có slide** — mỗi trang ≥1 con số / trích dẫn có nguồn / kết quả đo.
> Xuất PDF thành `demo-slides.pdf` ở thư mục gốc repo, nộp tại CP4 14:30 Thứ Bảy 28/11. Nộp PDF, không nộp link.

| # | Trang | Có gì | Số lấy từ | Xong |
|---|---|---|---|:---:|
| 1 | Người dùng & pain | Học viên L3A tự học pre-class buổi tối · Pain: lạc trong video/tài liệu dài, mất thời gian và hiểu sai kiến thức · Số liệu & trích dẫn người dùng thật | `evidence/summary.md` | ☑ |
| 2 | Vì sao chọn bài này | Bảng so sánh impact (700 học viên × 10 lần × 15 phút) + Các hướng đã cân nhắc và loại bỏ | `spec.md` §2 | ☑ |
| 3 | Giải pháp & Lát cắt | Lát cắt 1 câu: Học viên hỏi $\rightarrow$ AI trả lời kèm mã đoạn bài giảng $\rightarrow$ Học viên mở đúng đoạn đối chiếu · Sơ đồ luồng & cơ chế chặn rủi ro | `spec.md` §4 | ☑ |
| 4 | Demo live | Demo trực tiếp 1 trường hợp thông thường (tra mã bài giảng) + 1 trường hợp khó (hỏi thiếu thông tin / câu tấn công) · Video dự phòng: `Trợ giảng Pre-class · Nhóm GCD - Brave 2026-11-28 00-41-36.mp4` | `eval/benchmark.csv` | ☑ |
| 5 | **Đánh giá thế nào** | Dataset · Bộ câu thử 20 câu · 3 Metric đo lường (`metric_spec.yaml`) · Kết quả cải tiến Lượt 1 (80%) ➔ Lượt 2 (100%) so với chuẩn "Đạt" | `eval/README.md`, `eval/report.md` | ☑ |
| 6 | **Chi phí khi dùng thật** | Chi phí / task thành công (~2 ₫) · Mô phỏng 50 phiên với 3 kịch bản (145 - 436 - 721 người dùng) · Chi phí vận hành chỉ ~8.500 ₫/tháng | `cost/cost-estimate.md` | ☑ |
| 7 | Kết luận | Đánh giá tổng thể (Go / Iterate / Stop) dựa trên dữ liệu thật · Tác động nâng cao chất lượng chuẩn bị bài trước giờ lên lớp | `slides/outline.md` | ☑ |
| 8 | Nếu có thêm 1 tuần | 2–3 hướng nâng cấp: Nhúng video timestamp nhảy trực tiếp tới đoạn giảng; Tối ưu prompt caching giảm 50% chi phí; Mở rộng cho các môn học khác | `eval/report.md`, `validation/log.md` | ☑ |

**Trước khi lên:** tải repo về một máy khác (hoặc thư mục mới), chạy theo mục "Chạy trong 3 phút" của `README.md` · `.env` có trên máy demo, đã gọi thử 1 câu trong vòng 1 giờ trước giờ demo · video dự phòng mở được bằng cửa sổ ẩn danh · biết bản chạy thử sẽ làm gì với **1 câu thử lạ** của giám khảo.

---

### Phân công người thuyết trình:

| Trang | Nội dung | Người nói |
|---|---|---|
| Trang 1 – 8 (toàn bộ) | Trình bày toàn bộ bài thuyết trình: Bài toán, Pain, Giải pháp, Demo Live, Đánh giá, Chi phí và Định hướng nâng cấp | **Đỗ Đức Duẩn** (Đội trưởng) |

*(Các thành viên còn lại: hỗ trợ kỹ thuật, điều khiển máy chiếu / demo live và cùng tham gia trả lời câu hỏi Q&A của Ban giám khảo).*
