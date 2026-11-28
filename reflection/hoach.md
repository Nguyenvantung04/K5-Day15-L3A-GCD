# Reflection — Vũ Mạnh Hoạch

> Làm ở guide bước 5.3. Mỗi người một file: chép file này thành `reflection/<ten-khong-dau>.md` (viết thường, không dấu). Hạn: **23:59 Thứ Bảy 28/11**. Mỗi câu 3–6 dòng.

1. Vai trò + phần mình làm (trỏ tới file / commit):
Mình phụ trách chính mảng dữ liệu, metric, mô phỏng chi phí và slide thuyết trình của nhóm GCD (L3A). Các sản phẩm chính do mình thực hiện và nghiệm thu gồm: [data/DATA_CARD.md](data/DATA_CARD.md) (mô tả 2 bộ dữ liệu bài học và log tương tác preclass), [eval/metric_spec.yaml](eval/metric_spec.yaml) (định nghĩa 3 metric đo lường căn cứ), [cost/personas.yaml](cost/personas.yaml) cùng [cost/cost-estimate.md](cost/cost-estimate.md) (thiết lập 3 persona và mô phỏng 50 phiên thật ra $0.000073/task thành công), và [slides/outline.md](slides/outline.md) kèm file xuất [demo-slides.pdf](demo-slides.pdf) 8 trang chuẩn khung ở thư mục gốc.

2. AI hỗ trợ mình thế nào (việc gì, công cụ gì, chỗ nào phải sửa lại output AI):
Mình dùng coding agent kết hợp Google Gemini API (`gemini-flash-lite-latest`) và OpenAI API để hỗ trợ dàn layout slide bằng HTML/CSS chuẩn khổ A4 Landscape, viết kịch bản mô phỏng 50 phiên theo phân phối xác suất và tính toán tự động chi phí dự báo cho 436 học viên. Chỗ phải sửa: AI ban đầu sinh prompt bị dính định dạng JSON thô và chọn model cũ bị lỗi 404, mình đã chủ động cấu hình lại sang endpoint Google AI Studio mới nhất, bổ sung cơ chế fallback giải nén JSON và ép gắn mã đoạn trong `codebase/agent.py` để đảm bảo output luôn tuân thủ metric.

3. Một câu thử trượt của nhóm và mình học được gì từ nó:
Câu trượt tiêu biểu ở Lượt 1 là câu khó T05 ("Rate limit trả mã HTTP nào và cost guard trả mã nào?"). Model trả lời đúng kiến thức (429 và 402) nhưng lại xuất dạng JSON thô và quên gắn thẻ trích dẫn `[DAY14-05]` khiến câu trả lời bị đánh trượt metric `trich_dung_ma_doan`. Bài học mình rút ra là trong kiến trúc ứng dụng AI thực tế, không thể chỉ trông đợi vào prompt mà bắt buộc phải có guardrail lập trình chặt chẽ (hậu xử lý bóc tách định dạng và tự động bù mã đoạn có căn cứ từ công cụ tra cứu). Sau cải tiến này, nhóm đã nâng tỷ lệ đạt từ 16/20 (80%) lên tuyệt đối 20/20 (100%) ở Lượt 2.
