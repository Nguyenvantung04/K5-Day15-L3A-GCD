# Canvas — GCD · Track A

> Điền ở guide bước 1.4. CP1 17:00 Thứ Sáu 27/11: nộp bản đầu, đủ 7 dòng (dòng 4 được ghi giả thuyết + nguồn sẽ kiểm).
> CP2 19:30 Thứ Sáu 27/11: cập nhật (số bằng chứng đầu, lát cắt đã chốt) và điền dòng "Đã đổi gì so với CP1".

| # | Dòng | Nhóm điền |
|---|---|---|
| 1 | Track + lát cắt dự kiến | Track A (EdTech) — Trợ giảng pre-class trả lời có căn cứ theo mã đoạn bài giảng |
| 2 | Người dùng chính (một vai cụ thể — không phải "học viên nói chung") | Học viên lớp L3A học bài trên trang pre-class vào buổi tối trước giờ lên lớp |
| 3 | Pain một câu: ai — đang làm gì — vướng đâu — hậu quả | Học viên L3A khi tự học bài pre-class và gặp đoạn khó hiểu hoặc lỗi mini-lab phải tự tìm lại trong video/tài liệu dài hoặc hỏi ngoài, mất thời gian và dễ hiểu sai ý bài giảng. |
| 4 | Bằng chứng đầu — CP1: giả thuyết + nguồn sẽ kiểm · CP2: số đầu tiên + 1 trích dẫn | **Số đầu (đào data):** 231/557 (41,5%) câu trả lời của trợ giảng dưới video không dẫn mốc bài giảng nào; 236/1.061 (22,2%) câu hỏi bị chấm "không bám bài"; nhưng chỉ 79/1.091 (7,2%) lượt có tua lại video trong 120 s sau khi được trả lời → chưa chứng minh "mất thời gian tìm lại" (`evidence/data-mining.md`, script `evidence/count.py`). **Ví dụ data:** lượt `C00014` vừa thiếu ngữ cảnh vừa không dẫn mốc nào. **Trích dẫn phỏng vấn:** *(CHƯA CÓ — Minh điền nguyên văn từ `evidence/interviews/P1.md`)* |
| 5 | **Lát cắt MỘT CÂU** (1 người dùng · 1 việc · 1 quyết định AI · 1 kết quả) | Một học viên L3A · gửi câu hỏi về nội dung bài học pre-class · AI quyết định trả lời kèm mã đoạn bài giảng nếu tìm thấy căn cứ, hoặc nói "không có trong bài" / hỏi lại nếu mơ hồ · học viên mở đúng đoạn để tự kiểm tra và hiểu bài nhanh hơn. |
| 6 | AI tự làm đến đâu + 1 dòng lý do: sai thì ai chịu gì | AI tự trả lời khi tìm thấy đoạn tài liệu khớp, không có thì từ chối / gợi ý hỏi TA; sai thì học viên hiểu nhầm kiến thức hoặc mất thời gian tìm sai chỗ, nên bắt buộc gắn mã đoạn để học viên tự đối chiếu. |
| 7 | Phân công có tên | Đỗ Đức Duẩn (Đội trưởng: spec, điều phối, nộp CP) · Nguyễn Văn Tùng (codebase & AI model) · Nguyễn Đức Minh (đào data, phỏng vấn & bộ câu thử) · Vũ Mạnh Hoạch (data card, metric, chi phí & slide) |
| — | *(CP2)* Đã đổi gì so với CP1 | (1) Đổi thước đo bằng chứng: `chat.csv` không có câu chữ học viên nên không đếm được "câu hỏi tìm lại khái niệm"; chuyển sang đếm "câu trả lời không dẫn mốc bài" (41,5%) và dùng phỏng vấn để kiểm phần "vì sao". (2) Chốt lát cắt thành workflow cố định 4 bước (chặn đầu vào → `search_lesson` → model chọn TRA_LOI / HOI_LAI / KHONG_CO → code kiểm mã đoạn), `spec.md` §4. (3) Data chỉ 24,8% câu hỏi gửi buổi tối → bỏ nhấn mạnh "buổi tối" ở dòng 2 khi có thêm phỏng vấn. |
