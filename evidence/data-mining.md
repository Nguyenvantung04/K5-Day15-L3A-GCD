# Đào data — cách đếm và kết quả

> Điền ở guide bước 1.2. Script: `evidence/count.py` — chạy lại ra cùng số:
> `python evidence/count.py <đường-dẫn-tới-data/preclass>`
> Repo chỉ chứa số đã tổng hợp và vài mã dòng ví dụ (đã ẩn danh) — không chép lại nguyên file data.

## 1. Cách đếm — viết TRƯỚC khi chạy

- Data dùng: `data/preclass/` (data BTC cấp) — `chat.csv`, `events.csv`, `answers.csv` · 05/11/2026 → 25/11/2026 (Day01 → Day13)
- Đếm gì:
  - (A) ai hỏi trợ giảng, hỏi bao nhiêu, lúc nào, câu dài bao nhiêu
  - (B) câu trả lời của trợ giảng có dẫn mốc bài giảng không (`agent_replied.data.moc_trich_dan` rỗng hay không) và có bị thiếu ngữ cảnh không (`missing_context`)
  - (C) trong 120 giây sau khi được trả lời, học viên có tua cùng video không (`video_seeked`, tách `by = player` và `by = link`)
  - (D) giám khảo AI chấm câu hỏi của học viên bám bài tới đâu (`answers.csv` `rubric_bam_bai`)
- Trên tập nào: câu hỏi `chat.csv` có `channel = video_question` và `agent_id = teaching_assistant` (bỏ thảo luận với bạn học AI và câu trong buổi lớp)
- **Mẫu số là gì:**
  - (A) 1.091 câu hỏi trợ giảng · 436 người có hoạt động (README data) · 144 người đã hỏi
  - (B) chỉ tính các lượt **có ghi** trường `moc_trich_dan`: 557 lượt, từ 13/11 trở đi (trường này không có trước đó)
  - (C) 1.091 lượt trả lời · (D) 1.061 câu đã chấm (`trang_thai_cham = da_cham`)
- Chuẩn hoá: giờ UTC → giờ VN (+7) · mã video ở `video_seeked` (`d01-r1-v05`) và `agent_replied` (`Day01/d01-r1-v05.txt`) đưa về cùng dạng trước khi nối
- Script / công thức: `evidence/count.py` (chỉ dùng thư viện chuẩn Python)

## 2. Đọc trước, đếm sau

Đã đọc `README.md`, `column_dictionary.csv`, `event_types.csv` và vài dòng đầu `chat.csv`, `events.csv`. Các *kiểu* hành vi thấy được:
- Học viên hỏi trợ giảng ngay dưới video; **không có câu chữ**, chỉ có độ dài câu hỏi / câu trả lời
- Trợ giảng có thể dẫn "mốc giây" trong bài (`moc_trich_dan`), học viên bấm được (`video_seeked` với `by = link`)
- Hệ thống tự ghi khi trợ giảng thiếu ngữ cảnh (`missing_context`) và khi học viên hỏi lại cùng câu (`ask_count`)
- Câu học viên nhắn được giám khảo AI chấm mức bám bài 0–2

## 3. Kết quả

| Đếm gì | x / N | % | Ghi chú |
|---|---|---|---|
| **Trợ giảng trả lời KHÔNG dẫn mốc bài giảng nào** | 231 / 557 | **41,5%** | lượt có ghi trường `moc_trich_dan` (13/11–25/11). Vượt ngưỡng 30% của giả thuyết (`evidence/hypothesis.md`) — nhưng đây là "câu trả lời không trỏ về đoạn", không phải "câu hỏi tìm lại khái niệm" |
| Trợ giảng bị đánh dấu thiếu ngữ cảnh (`missing_context = true`) | 99 / 1.091 | 9,1% | |
| Người có hoạt động từng hỏi trợ giảng dưới video | 144 / 436 | 33,0% | |
| Người đã hỏi mà hỏi ≥ 3 câu | 89 / 144 | 61,8% | người đã dùng thì dùng lặp lại |
| Câu hỏi gửi 18:00–23:59 giờ VN | 271 / 1.091 | 24,8% | không ủng hộ mạnh "học buổi tối" ở canvas dòng 2 |
| Câu hỏi ≤ 15 ký tự (rất ngắn, dễ mơ hồ) | 115 / 1.091 | 10,5% | trung vị độ dài câu hỏi: 57 ký tự |
| Câu hỏi được chấm `rubric_bam_bai = 0` (không liên quan bài) | 236 / 1.061 | 22,2% | 1 điểm: 39,8% · 2 điểm (trỏ đúng ý cụ thể): 38,0% — gợi ý cần đường "không có trong bài" và "hỏi lại" |
| Hỏi lại cùng câu (`ask_count ≥ 2`) | 15 / 137 | 10,9% | chỉ 137 lượt `chat_sent` có ghi `ask_count` |
| Sau khi được trả lời, tua cùng video bằng thanh video trong 120 s | 79 / 1.091 | 7,2% | **tín hiệu yếu** cho "phải tự tìm lại đoạn trong video" |
| Sau khi được trả lời, bấm link mốc giây trong 120 s | 12 / 1.091 | 1,1% | cả khoá chỉ có 40 lượt tua bằng link |

**Kết luận tạm (CP2):** 41,5% câu trả lời của trợ giảng không trỏ về mốc nào trong bài → học viên không có chỗ để tự đối chiếu, khớp pain ở canvas dòng 3. Nhưng hành vi "tua đi tìm lại sau khi được trả lời" chỉ thấy ở 7,2% lượt, nên data **chưa chứng minh** học viên mất thời gian tìm lại — cần phỏng vấn để kiểm (mục 5).

## 4. ≥5 ví dụ cụ thể (mã dòng đã ẩn danh, không đoán ai là ai)

1. `C00002` — trợ giảng trả lời không dẫn mốc giây nào (`moc_trich_dan` rỗng)
2. `C00014` — vừa thiếu ngữ cảnh (`missing_context = true`) vừa không dẫn mốc nào
3. `C00031` — trợ giảng bị đánh dấu thiếu ngữ cảnh
4. `C00049` — trong 120 s sau khi được trả lời, học viên tua cùng video bằng thanh video
5. `C00062` — sau khi được trả lời, học viên vừa bấm link mốc giây vừa tua thanh video cùng video

## 5. Giới hạn của data

Data cho biết người ta **làm gì**, không cho biết **vì sao**. Thiếu gì, lệch về phía nào:
- **Không có câu chữ** câu hỏi / câu trả lời → không biết câu hỏi thuộc loại nào, câu trả lời có đúng không, mốc giây dẫn có đúng chỗ không.
- `moc_trich_dan` chỉ có từ 13/11 (557/1.091 lượt), nên 41,5% chưa đại diện cho cả khoá; mốc giây trong video không giống hệt "mã đoạn" của lát cắt.
- Tua video trong 120 s không chắc là "đi tìm lại đoạn"; người tìm trong tài liệu khác hoặc hỏi ngoài (Zalo, bạn bè) không để lại dấu vết.
- Chỉ 33% người hoạt động từng hỏi trợ giảng → số liệu lệch về nhóm hay hỏi.

→ Kiểm lại bằng phỏng vấn 3–5 học viên L3A ngoài nhóm (`evidence/interviews/P1.md`…): lần gần nhất gặp đoạn khó trong bài pre-class thì làm gì, mất bao lâu, câu trả lời của trợ giảng có chỉ ra đoạn nào không, có mở lại đoạn đó không.
