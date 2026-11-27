# Data card — dữ liệu bản chạy thử dùng

## Dataset 1 · `data/lessons.json` (Kho đoạn bài giảng mẫu AI20K L3)

| | |
|---|---|
| Dùng để làm gì | Nguồn căn cứ cho công cụ `search_lesson` trong `codebase/tools.py` |
| Từ đâu | Nhóm tự biên soạn tóm tắt ngắn các khái niệm cốt lõi Day 11 & Day 14 (không chép nguyên tài liệu khóa) |
| Xử lý những bước gì | Chuẩn hóa mỗi đoạn thành JSON gồm 3 trường `code`, `title`, `text` để tra cứu theo từ khóa |
| Số dòng / số đoạn | 12 đoạn (`DAY14-01` .. `DAY14-11`, `DAY11-01`) |
| Phiên bản / ngày lấy | 27/11/2026 (v1) |
| Nhãn | `synthetic` (tóm tắt kiến thức khóa học do nhóm tự viết) |
| Giới hạn | Chưa bao phủ toàn bộ 15 ngày học; các câu hỏi ngoài 12 đoạn này phải trả lời "không có trong tài liệu" |

**Ghi chú:** Dữ liệu tự dựng trong `data/lessons.json` chỉ dùng để chạy thử bản demo và bộ eval, **không** dùng làm bằng chứng pain.

## Nguồn câu thử CP3

`T13–T16` mô phỏng câu hỏi cực ngắn từ các độ dài quan sát trong `chat.csv`. Mã bản ghi và phép biến đổi nằm trong cột `source`. Văn bản input do nhóm dựng lại từ metadata; bộ log BTC không có nội dung chat gốc. `T17–T20` là tình huống tự viết. 12 câu CP2 được giữ nguyên.
