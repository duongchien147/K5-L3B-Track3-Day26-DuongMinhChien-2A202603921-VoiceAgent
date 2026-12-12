# Báo cáo nộp bài

## Người nộp

- Họ tên: Dương Minh Chiến.
- MSSV: 2A202603921.
- Lớp: L3B.
- Hình thức: cá nhân.
- Domain: thông tin công khai Elite Fitness; bản demo học tập, không phải đại diện chính thức.
- Nguồn thật: [knowledge/SOURCES.md](../knowledge/SOURCES.md), 5 trang chính thức truy cập 12/12/2026.
- Công việc và trạng thái: [LAB_CHECKLIST.md](../LAB_CHECKLIST.md).

## Video demo

Cần 1–2 phút có tiếng và màn hình: trả lời đúng, từ chối ngoài phạm vi, ngắt lời bot.
Đặt quyền “Bất kỳ ai có đường liên kết đều xem được” và mở thử ở cửa sổ ẩn danh.

**Link video:** [Xem video demo](https://drive.google.com/file/d/1LH4ixerSDSppkFocfQjMQjkLEufzr4LH/view?usp=sharing).

Đã kiểm tra truy cập công khai không đăng nhập: HTTP 200, file
`Screen Recording 2026-12-12 222636.mp4`, thời lượng **93,533 giây (1 phút 33 giây)**.
Video có hình H.264 và âm thanh AAC. Đối chiếu khung hình, bản nhận dạng âm thanh và log phiên
`a5ba1bd9` cho thấy:

- Có lời giới thiệu/câu hỏi của người làm và câu trả lời của bot trong bản âm thanh đã trích xuất.
- Có câu trả lời hotline **1900 9091** và các nhóm lớp học phù hợp nguồn.
- Có câu hỏi giá vàng và bot từ chối vì ngoài tài liệu.
- Khi bot đang nói về nhóm lớp học, người dùng chuyển sang hỏi tổng đài; log ghi
  `interrupted=true`, sau đó bot trả hotline. Video thể hiện chuyển sang câu hỏi mới.

Bản video/audio tải để kiểm tra chỉ nằm trong `logs/` đã gitignore, không đưa vào repo.

## Kết quả đã kiểm chứng

- 20 FAQ có nguồn, danh bạ 11 CLB, 24 câu eval (4 ngoài phạm vi).
- Retrieval đã đo: 24/24 = 100%; không coi đây là độ chính xác end-to-end.
- Phiên micro đầu tiên b943235f đã được người dùng xác nhận thành công; log có 2 câu STT, hai tool và 3 mẫu latency, trung bình 2.698s. Đây là thử tự do, chưa phải bộ đánh giá chính thức.
- Đã đo 5 chủ đề trên 3 profile (17 lượt gồm hỏi lại), chọn balanced: nội dung 5/5 ngay lần đầu, avg 2.862s/p90 3.225s. Báo cáo [TUNING_RESULTS](../docs/TUNING_RESULTS.md) giữ cả lượt lỗi và hỏi lại.
- Đã thực hiện đủ 24 chủ đề trong session fd7fdf50, balanced vi-aliases-v1: **18/24 đạt nội dung sau hỏi lại**, **16/24 ngay phản hồi đầu**; 14/20 trong phạm vi, 4/4 ngoài phạm vi. Sáu câu chưa đạt và ba câu thêm chi tiết ngoài KB được báo cáo nguyên trạng.
- Phiên chính thức có 35 đoạn STT và 32 mẫu latency, avg 2.307s/p90 3.310s. Không coi 35 đoạn STT là 35 câu đánh giá hoặc trộn số liệu với bộ tuning.
- Đã kiểm tra video demo 1 phút 33 giây, có nội dung hai phía âm thanh, câu đúng/từ chối/ngắt lời và link Drive truy cập công khai; chưa hoàn tất nộp LMS/CI. Không tuyên bố toàn bộ câu voice đều đúng.
- Đã thay Deepgram bằng Cartesia STT ink-whisper, dùng chung key với TTS; batch và streaming nhận đúng câu tiếng Việt tổng hợp. Không coi smoke test tổng hợp là kết quả voice của người dùng.
- Tài liệu: [ARCHITECTURE](../ARCHITECTURE.md), [EVALUATION](../docs/EVALUATION.md).

## Khai báo sử dụng AI

| Công cụ | Phần sử dụng |
| --- | --- |
| Antigravity (Gemini) | Theo khai báo ban đầu của repo: tạo domain FitLife mô phỏng, FAQ/lịch/eval, triển khai bản đầu bài B/C/D và khung tài liệu |
| OpenAI Codex | Đọc tiêu chí LAB, lập checklist; kiểm tra nguồn Elite Fitness trực tiếp; biên soạn lại FAQ/eval/danh bạ có dẫn nguồn; thay tool lịch giả trong pipeline; sửa xử lý lỗi, bằng chứng tool, latency và bảng xuất; thêm profile tuning/test và cập nhật tài liệu |

Không dùng AI để tạo số latency, transcript, video hoặc kết luận end-to-end chưa đo.
Người nộp cần đọc và giải thích được pipeline, cách retrieval tính điểm, cách chọn tool, VAD và cách đo latency.
