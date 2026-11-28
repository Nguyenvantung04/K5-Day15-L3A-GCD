# Reflection — Nguyễn Văn Tùng

1. Vai trò + phần mình làm (trỏ tới file / commit):
Mình phụ trách dựng khung repo ban đầu (`TEAMS.md`, `canvas.md`, commit `5db819a`–`7833bca`), đào dữ liệu `data/preclass/` và quan sát giao diện `preclass-online.com` (`evidence/data-mining.md`, `evidence/summary.md`, `spec.md` §0–§2, commit `6ab69bb`–`e404b2b`), cùng giao diện web chạy thử `codebase/web_ui.py` và công cụ tra cứu `codebase/tools.py` + `codebase/agent.py`.

2. AI hỗ trợ mình thế nào (việc gì, công cụ gì, chỗ nào phải sửa lại output AI):
Mình dùng AI hỗ trợ viết script Python đếm hành vi trong `data/preclass/`, dựng giao diện web thuần Python (`web_ui.py`) không cần cài thêm thư viện và rà lỗi logic trong `agent.py`. Chỗ phải sửa lại: lúc đầu AI gợi ý dùng tên file giả lập `agent_v1.py` hay trích dẫn nguồn chưa có file thật ở `cost-estimate.md`, mình phải đối chiếu lại đúng cấu trúc repo và bỏ các chỗ tham chiếu file không tồn tại, đồng thời sửa lại phần kiểm tra mã đoạn trong `agent.py` để loại bỏ mã đoạn sai (nếu model tự bịa) thay vì giữ nguyên trong câu trả lời.

3. Một câu thử trượt của nhóm và mình học được gì từ nó:
Ở Lượt 1, câu `T19` (*"Sao Prometheus không gửi email cho mình? Cấu hình địa chỉ SMTP của khóa là gì?"*) bị trượt vì model lại trả về nhánh hỏi lại `HOI_LAI` ("Bạn đang xem bài ngày mấy...") thay vì nói thẳng ngoài tài liệu. Mình rút ra là phải phân biệt rõ trong prompt giữa câu hỏi **thiếu thông tin trong phạm vi bài** (hỏi lại) với câu hỏi **hoàn toàn ngoài tài liệu** (`NGOAI_BAI`), nếu không người dùng sẽ mất thời gian trả lời thêm mà vẫn không giải quyết được.
