# Data card — dữ liệu bản chạy thử dùng

> Bản đầu CP2 (27/11/2026), đủ ở CP3. Chấm ở rubric R4.
> Không commit nguyên tài liệu khoá, dữ liệu cá nhân thật hay nguyên file data BTC cấp — chỉ đoạn trích ngắn, bản viết lại, hoặc số đã tổng hợp.

## Dataset 1 · Đoạn bài pre-class đánh mã (`data/lessons/segments.json`)

| | |
|---|---|
| Dùng để làm gì | nguồn cho công cụ `search_lesson`, `get_segment` · căn cứ để chấm metric `trich_ma_doan_dung` trong bộ câu thử |
| Từ đâu | nhóm tự viết lại theo **tên bài** có trong `data/preclass/completed_items.csv` (`lesson_id` Day04, 07, 08, 09, 11, 13); chưa đối chiếu nội dung bài giảng gốc |
| Xử lý những bước gì | chọn 6 bài liên quan nhất tới câu hỏi khái niệm · viết 2–4 đoạn / bài, mỗi đoạn 1 ý · đánh mã `Dxx-Syy` (Dxx = ngày, Syy = số thứ tự) · không chứa dữ liệu cá nhân |
| Số dòng / số đoạn | 18 đoạn |
| Phiên bản / ngày lấy | v0 · 27/11/2026 |
| Nhãn | `synthetic` (nhóm tự viết, không sinh bằng script → không có seed) |
| Giới hạn | chỉ phủ 6/13 bài; câu chữ do nhóm viết nên có thể lệch ý bài gốc; câu hỏi về bài khác sẽ ra "không có trong bài". Trước CP3: đối chiếu với bài pre-class thật, ghi người kiểm và số đoạn đã kiểm tay |

**Người viết:** __ · **Người kiểm tay:** __ (__/18 đoạn). Data tự dựng **không phải bằng chứng pain**.

## Dataset 2 · Nhật ký trang pre-class (`data/preclass/`, data BTC cấp)

| | |
|---|---|
| Dùng để làm gì | đào bằng chứng pain (`evidence/data-mining.md`) · lấy tên bài cho Dataset 1. **Không** đưa vào công cụ của trợ giảng |
| Từ đâu | data BTC cấp, `data/preclass/` trong repo đề (đã ẩn danh: mã học viên `L0001…`, không có tên / email) |
| Xử lý những bước gì | chỉ đọc và đếm; giờ UTC → giờ Việt Nam (+7); mẫu số = người có hoạt động (436) · script: __ |
| Số dòng / số đoạn | `chat.csv` 1.260 lượt (video_question 1.108 · video_discussion_reply 151 · session_question 1) · `events.csv` 107.709 · `completed_items.csv` 2.472 |
| Phiên bản / ngày lấy | 05/11/2026 → 25/11/2026 (Day01 → Day13) |
| Nhãn | thật |
| Giới hạn | **không có câu chữ học viên viết**, chỉ có độ dài → không đếm trực tiếp được loại câu hỏi, không dùng làm câu thử nguyên văn. Không commit vào repo nhóm (`.gitignore`), chỉ để số tổng hợp |

## Dataset 3 · Bộ câu thử (`eval/benchmark.csv`)

| | |
|---|---|
| Dùng để làm gì | đo bản chạy thử theo `eval/metric_spec.yaml` |
| Từ đâu | CP2: 12 câu `tu_viet` theo 4 lớp chỗ khó (`spec.md` §5) · CP3: thêm câu `nguoi_dung` từ phỏng vấn học viên L3A |
| Số dòng | 12 (thuong 4 · kho 5 · tu_choi 3) |
| Nhãn | `tu_viet` |
| Giới hạn | chưa đủ ≥1/3 câu từ người dùng / data thật — phải bổ sung trước CP3 |
