# Canvas — GCD · Track A

> Điền ở guide bước 1.4. CP1 17:00 Thứ Sáu 27/11: nộp bản đầu, đủ 7 dòng (dòng 4 được ghi giả thuyết + nguồn sẽ kiểm).
> CP2 19:30 Thứ Sáu 27/11: cập nhật (số bằng chứng đầu, lát cắt đã chốt) và điền dòng "Đã đổi gì so với CP1".

| # | Dòng | Nhóm điền |
|---|---|---|
| 1 | Track + lát cắt dự kiến | Track A (EdTech) — Trợ giảng pre-class trả lời có căn cứ theo mã đoạn bài giảng |
| 2 | Người dùng chính (một vai cụ thể — không phải "học viên nói chung") | Học viên lớp L3A học bài trên trang pre-class vào buổi tối trước giờ lên lớp |
| 3 | Pain một câu: ai — đang làm gì — vướng đâu — hậu quả | Học viên L3A khi tự học bài pre-class và gặp đoạn khó hiểu hoặc lỗi mini-lab phải tự tìm lại trong video/tài liệu dài hoặc hỏi ngoài, mất thời gian và dễ hiểu sai ý bài giảng. |
| 4 | Bằng chứng đầu — CP1: giả thuyết + nguồn sẽ kiểm · CP2: số đầu tiên + 1 trích dẫn | Đào `data/preclass/` (`1.260` lượt chat): `145/436` (33.3%) học viên hoạt động dùng AI; `831/1.260` (66.0%) lượt chat nằm trong chuỗi hỏi ≥3 lần cùng 1 video (vd `L0424` hỏi 5 lần trong 5 phút lúc `20:55–21:00 VN` ở `Day01/d01-r1-v02.txt`); `21.3%` (`261/1.223`) câu chat bị chấm `rubric_bam_bai = 0`. |
| 5 | **Lát cắt MỘT CÂU** (1 người dùng · 1 việc · 1 quyết định AI · 1 kết quả) | Một học viên L3A · gửi câu hỏi về nội dung bài học pre-class · AI quyết định trả lời kèm mã đoạn bài giảng nếu tìm thấy căn cứ, hoặc nói "không có trong bài" / hỏi lại nếu mơ hồ · học viên mở đúng đoạn để tự kiểm tra và hiểu bài nhanh hơn. |
| 6 | AI tự làm đến đâu + 1 dòng lý do: sai thì ai chịu gì | AI tự trả lời khi tìm thấy đoạn tài liệu khớp, không có thì từ chối / gợi ý hỏi TA; sai thì học viên hiểu nhầm kiến thức hoặc mất thời gian tìm sai chỗ, nên bắt buộc gắn mã đoạn để học viên tự đối chiếu. |
| 7 | Phân công có tên | Đỗ Đức Duẩn (Đội trưởng: spec, điều phối, nộp CP) · Nguyễn Văn Tùng (codebase & AI model) · Nguyễn Đức Minh (đào data, phỏng vấn & bộ câu thử) · Vũ Mạnh Hoạch (data card, metric, chi phí & slide) |
| — | *(CP2)* Đã đổi gì so với CP1 | Chốt workflow cố định 3 bước trong `spec.md` §4 (Guardrail -> `search_lesson` -> LLM gắn mã đoạn), tạo kho 12 đoạn mẫu `data/lessons.json`, 12 câu `benchmark.csv`, 3 metric và chốt chuẩn "đạt" (>= 80% tổng, 100% câu từ chối) trong `spec.md` §7. |
