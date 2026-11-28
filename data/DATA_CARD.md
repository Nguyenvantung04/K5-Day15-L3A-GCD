# Data card — dữ liệu bản chạy thử dùng

## Dataset 1 · `data/lessons.json` (Kho đoạn bài giảng mẫu AI20K L3)

| | |
|---|---|
| Dùng để làm gì | Nguồn căn cứ cho công cụ `search_lesson` trong `codebase/tools.py` |
| Từ đâu | Nhóm tự biên soạn tóm tắt ngắn các khái niệm cốt lõi từ Day 01 đến Day 15 (không chép nguyên tài liệu khóa) |
| Xử lý những bước gì | Chuẩn hóa mỗi đoạn thành JSON gồm 3 trường `code`, `title`, `text` để tra cứu theo từ khóa |
| Số dòng / số đoạn | 25 đoạn (`DAY01-01`..`DAY13-01`, `DAY14-01`..`11`, `DAY15-01`) |
| Phiên bản / ngày lấy | 28/11/2026 (v2 — mở rộng đủ 15 ngày cho demo) |
| Nhãn | `synthetic` (tóm tắt kiến thức khóa học do nhóm tự viết) |
| Giới hạn | Tóm tắt 1–2 câu ý chính mỗi ngày (giữ nguyên mã `DAY14-01`..`11` và `DAY11-01` của bộ eval); các câu hỏi ngoài phạm vi 25 đoạn này phải trả lời "không có trong tài liệu" |

**Ghi chú:** Dữ liệu tự dựng trong `data/lessons.json` chỉ dùng để chạy thử bản demo và bộ eval, **không** dùng làm bằng chứng pain.

## Nguồn câu thử CP3

`T13–T16` mô phỏng câu hỏi cực ngắn từ các độ dài quan sát trong `chat.csv`. Mã bản ghi và phép biến đổi nằm trong cột `source`. Văn bản input do nhóm dựng lại từ metadata; bộ log BTC không có nội dung chat gốc. `T17–T20` là tình huống tự viết. 12 câu CP2 được giữ nguyên.
