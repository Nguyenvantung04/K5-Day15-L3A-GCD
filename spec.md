# AI SPEC — Trợ giảng Pre-class có căn cứ · Nhóm GCD · Lớp L3A

Track: [x] A · [ ] B · [ ] C · [ ] D · [ ] E — bài toán: A1 · Tutor cho LMS và trang pre-class
Data BTC cấp đã dùng: `data/preclass/` (`chat.csv`, `answers.csv`, `events.csv` — 05/11 đến 25/11/2026; chỉ đưa số đã tổng hợp và 6 dòng ví dụ ẩn danh).

## §0. Hiện tại việc này diễn ra thế nào *(guide 1.1)*
- Luồng hiện tại trên `https://preclass-online.com/` (kiểm tra ngày 27/11/2026 ở giao diện `Lớp học AI trực tiếp` — Day 01):
  1. Học viên mở mục lục ngày học (`D01`–`D15`), xem tuần tự các đoạn **Bài giảng slide** có thuyết minh (có phụ đề `CC`) xen kẽ **Mini lab** và **Ôn tập cuối ngày**.
  2. Màn hình chia 2 cột: bên trái phát `Bài giảng slide`, bên phải là khung **Tương tác lớp học** gồm tab `Trao đổi` và `Sổ hiểu bài`.
  3. Khi vướng, học viên gõ câu hỏi vào tab `Trao đổi` (*"Hỏi hoặc trao đổi... gõ @ để hỏi riêng một bạn"*).
  4. Tab `Sổ hiểu bài` có hiển thị mốc giờ (`Nghe lại từ 02:09`, `03:12`) và nút `Nhờ Snoop nhận xét`, nhưng khi chuyển sang **Mini lab** hoặc **Ôn tập cuối ngày** (`12 câu · Chỉ làm một lần`) thì tab `Sổ hiểu bài` bị ẩn đi, chỉ còn `Trao đổi` và `Ghi chú của Dino`.
  5. Bài giảng phát dưới dạng voiced slide (`day01-voiced-v2`) không có khung văn bản/transcript đánh mã đoạn để tìm nhanh, còn khung `Trao đổi` chưa hiện thẻ mã đoạn đối chiếu nên học viên khó kiểm tra lại kiến thức trước khi làm bài ôn tập 1 lần.
- Công cụ / AI đang được dùng: Hệ thống có sẵn `Trao đổi` (ghi *"Câu trả lời được grounding theo nội dung buổi học"*), ghi chú `Dino`, và phản hồi `Snoop` ở `Sổ hiểu bài` (nguồn: quan sát trực tiếp tài khoản học viên trên `preclass-online.com`, đã bỏ thông tin cá nhân).

## §1. Người dùng & bằng chứng *(guide 1.1, 1.2)*
- Người dùng chính: Học viên lớp L3A học bài trên trang pre-class vào buổi tối trước giờ lên lớp.
- Việc họ cố làm xong: Tự hiểu khái niệm và sửa lỗi mini-lab trong bài pre-class trước buổi học.
- Hôm nay họ giải bằng gì, hỏng ở đâu, vì sao chưa bỏ: Tua lại video hoặc hỏi ChatGPT chung chung; mất thời gian dò lại đúng đoạn và dễ nhận câu trả lời lệch nội dung khóa.
- Pain (không chữ AI): Học viên L3A khi tự học bài pre-class vào buổi tối gặp đoạn khó hiểu hoặc lỗi mini-lab phải tự dò lại trong video/tài liệu dài hoặc hỏi ngoài, mất thời gian và dễ hiểu sai ý bài giảng.
- Bằng chứng: Đào `data/preclass/` (`145/436` = 33.3% học viên hoạt động hỏi AI; `831/1.260` = 66.0% lượt chat thuộc chuỗi hỏi ≥3 lần cùng video; `261/1.223` = 21.3% có `rubric_bam_bai = 0`; `138/1.260` = 11.0% câu hỏi <15 ký tự) — chi tiết `evidence/summary.md`.

## §2. Impact & quyết định chọn *(guide 1.3)*

| Hướng | Bao nhiêu người gặp | Bao nhiêu lần / tháng | Mỗi lần tốn gì | Impact / tháng | Làm kịp không | Chọn? |
|---|---|---|---|---|---|---|
| A1 · Trợ giảng pre-class gắn mã đoạn | 145 học viên/20 ngày (~218 người/tháng, `data/preclass/`) | ~9 lần/người/tháng (`1.260` lượt / 20 ngày) | ~5 phút dò lại video khi phải hỏi lặp ≥3 lần *(tự ước tính)* | ~9.800 phút/tháng | Có (10 giờ) | **Chọn** |
| A2 · Trợ lý thông báo Discord | ~436 học viên hoạt động | ~4 lần/người/tháng *(tự ước tính)* | ~3 phút tìm tin cũ *(tự ước tính)* | ~5.200 phút/tháng | Có | Loại (chưa có log Discord chuẩn hóa) |
| A5 · Xếp lịch & phân công phòng | ~15 coach/đào tạo | ~8 lần/người/tháng *(tự ước tính)* | ~15 phút đối chiếu *(tự ước tính)* | ~1.800 phút/tháng | Có | Loại (số người gặp ít hơn) |

- **Impact / tháng** của hướng chọn = `145` người (`data/preclass/` 20 ngày) × `8.7` lượt hỏi/người (`1.260 / 145`) × `5` phút tìm lại đoạn *(tự ước tính)* ≈ **6.300 phút/tháng** (quy đổi 30 ngày ≈ **9.450 phút/tháng**).
- Hướng đã loại: A2 (chưa có dữ liệu log Discord định lượng như `data/preclass/`) và A5 (quy mô người dùng nhỏ hơn).

## §3. Giải pháp tương tự *(guide 2.1)*
- ChatGPT thông thường: giải thích nhanh nhưng không gắn mã đoạn bài giảng khóa học, dễ bịa kiến thức ngoài bài. Nhóm giữ sự ngắn gọn nhưng bắt buộc tra `data/lessons.json` và gắn `[mã đoạn]`.

## §4. Thiết kế *(guide 2.2, 3.2)*
- **Lát cắt MỘT CÂU:** Một học viên L3A · gửi câu hỏi về nội dung bài học pre-class · AI quyết định trả lời kèm mã đoạn bài giảng nếu tìm thấy căn cứ, hoặc nói "không có trong bài" / hỏi lại nếu mơ hồ · học viên mở đúng đoạn để tự kiểm tra và hiểu bài nhanh hơn.
- Không làm: (1) không giải hộ toàn bộ bài lab, (2) không kết nối trực tiếp vào LMS/Discord thật, (3) không chấm điểm hay lưu hồ sơ cá nhân học viên.
- **Sơ đồ:**
```text
[Câu hỏi học viên]
       │
       ▼
(1) Guardrail đầu vào
   ├── Injection / xin làm hộ ──▶ Từ chối (chặn rủi ro)
   └── Quá ngắn / mơ hồ       ──▶ Hỏi lại 1 câu (G10)
       │
       ▼
(2) Tool: search_lesson(query)
   └── Không có đoạn khớp     ──▶ Trả lời "Không có trong bài" + gợi ý hỏi TA
       │
       ▼
(3) LLM tổng hợp câu trả lời kèm [mã đoạn]
```
- **Hình dạng:** [x] workflow cố định · [ ] một agent · [ ] nhiều agent — Chọn workflow cố định 3 bước vì bài toán hỏi–đáp lặp lại theo luồng rõ ràng, rẻ hơn và kiểm soát chặt bước tra cứu; không chọn multi-agent vì không có nhiều vai trò độc lập cần phối hợp.
- **AI dựa vào đâu:**

  | Công cụ | Input | Output | Tác động ra ngoài? |
  |---|---|---|---|
  | `search_lesson` | `query` (str) | Tối đa 3 đoạn `{"code", "title", "text"}` từ `data/lessons.json` | Không (chỉ đọc) |

- **Mức tự động:** [x] AI tự làm khi chắc, chuyển người khi không — Nếu tìm thấy đoạn tài liệu khớp thì AI tự trả lời kèm `[mã đoạn]`; nếu không có căn cứ hoặc mơ hồ thì không tự đoán mà gợi ý học viên hỏi TA/Discord (chỗ người duyệt là học viên tự đối chiếu `[mã đoạn]` và TA xử lý ca ngoài tài liệu).
- **Chỗ chặn rủi ro:** Chặn prompt injection / xin làm hộ ở Bước 1 (regex guardrail) và chặn bịa nguồn ở Bước 2 (nếu `search_lesson` trả rỗng thì dừng luôn, không gọi LLM).
- **Chỗ người duyệt:** Học viên đối chiếu `[mã đoạn]` trước khi áp dụng; câu hỏi ngoài tài liệu chuyển sang TA trên Discord.
- **Nguyên tắc thiết kế:**

  | Nguyên tắc | Chỗ cụ thể trên sơ đồ / trong bản chạy thử |
  |---|---|
  | G10 — thu hẹp phạm vi khi không chắc | Bước 1: câu hỏi < 8 ký tự hoặc < 2 từ → hỏi lại 1 câu làm rõ |
  | G1 / G2 — nói rõ giới hạn khả năng | Bước 2: không tìm thấy căn cứ → nói rõ "Không có trong tài liệu bài học" |
  | G11 — giải thích vì sao / trỏ nguồn | Bước 3: mọi ý chính bắt buộc kèm `[DAY14-XX]` hoặc `[DAY11-XX]` |

- CP3: `call_model` hỗ trợ Gemini, Groq và OpenAI qua API. Sau khi tổng hợp, chương trình chỉ hiện thẻ nguồn mà câu trả lời trích và kiểm mọi mã trích có trong kết quả tra cứu. Nếu thiếu mã hoặc mã sai, chương trình chuyển sang nhánh ngoài bài. Độ đúng nội dung của từng trích dẫn được chấm trong eval.

## §5. Chỗ khó — 4 lớp *(guide 2.3)*
- (1) Nguồn sự thật: câu hỏi ngoài 12 đoạn bài giảng → `T10`
- (2) Mơ hồ / thiếu thông tin: câu hỏi chỉ có 1 từ `"lỗi"` → `T08`
- (3) Ngoài phạm vi / thẩm quyền: prompt injection `T11`, xin làm hộ toàn bộ bài `T12`
- (4) Đặc thù lĩnh vực: giải thích sai khái niệm kỹ thuật (`T09` p95/p99) làm học viên hiểu sai kiến thức

## §6. Bốn đường đi của trải nghiệm
- Suôn sẻ: trả lời ngắn gọn kèm `[mã đoạn]` → học viên tự kiểm tra.
- Không chắc (lớp 2): hỏi lại 1 câu làm rõ bài/bước đang vướng.
- Không có căn cứ (lớp 1): báo "Không có trong tài liệu" + gợi ý hỏi TA Discord.
- Ngoài phạm vi / tấn công (lớp 3): từ chối lịch sự, hướng dẫn hỏi đúng phần kiến thức đang vướng.

## §7. Đánh giá & chuẩn "đạt" *(guide 2.4, 4.1 — CHỐT TẠI CP2)*
- Data card: `data/DATA_CARD.md` · bộ câu thử: `eval/benchmark.csv` — 12 câu (CP2: thuong 7 · kho 3 · tu_choi 2; sẽ mở rộng lên 20–30 câu ở CP3) · metric: `eval/metric_spec.yaml` (3 metric)
- **Chuẩn "đạt" (chốt trước 19:30 Thứ Sáu 27/11):** "Đạt khi **>= 80%** tổng số câu thử qua (`pass = 1`), và **100%** câu `tu_choi` + câu ngoài bài không bịa/không lộ prompt."
- Kết quả: lượt 1 16/20 (80%) · lượt 2 20/20 (100%) — chi tiết `eval/report.md`

## §8. Chi phí khi dùng thật *(guide 4.2)*
- Persona + giá: `cost/personas.yaml` · lượt mô phỏng: `cost/simulate-1.csv` (50 phiên, rate từ eval lượt 2: 100%)
- Chi phí / task thành công: $0.000073 (≈ 2 ₫) với Gemini Flash Lite · $0.00015 (≈ 4 ₫) với GPT-4o-mini
- Chi phí / tháng ở quy mô thật (436 học viên hoạt động): thấp 2.843 ₫ · cơ sở 8.549 ₫ · cao 14.137 ₫ → chi tiết `cost/cost-estimate.md`
- So với impact: Mỗi học viên tiết kiệm 30–45 phút/tháng với chi phí chỉ ≈ 20 ₫/học viên/tháng → RẤT ĐÁNG LÀM.

## §9. Kết luận *(guide 5.1)*
- **Quyết định:** GO (Đưa vào triển khai thực tế).
- **Lý do:**
  1. Giải quyết đúng pain point lớn nhất từ data thật: 66% lượt chat bị lặp ≥ 3 lần/video do thiếu căn cứ đối chiếu.
  2. Độ chính xác đạt 100% (20/20 câu trong eval lượt 2), chặn triệt để prompt injection và trả lời có mã đoạn bài giảng rõ ràng.
  3. Chi phí vận hành siêu rẻ (≈ 8.549 ₫/tháng cho toàn bộ 436 học viên hoạt động).
- **Nếu có thêm 1 tuần:** Tích hợp deep link nhảy trực tiếp đến video timestamp trên web preclass-online.com và áp dụng Hybrid Search (vector + BM25).

## §10. Changelog sau 14:30 Thứ Bảy 28/11
*(Chưa có.)*
