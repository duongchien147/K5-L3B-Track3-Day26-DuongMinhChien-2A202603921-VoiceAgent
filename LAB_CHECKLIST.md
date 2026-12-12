# Checklist hoàn thiện LAB Day 26

Người làm: **Dương Minh Chiến — 2A202603921 — L3B**. Domain: **Elite Fitness — thông tin công khai**.
Căn cứ: [CHECKPOINTS](CHECKPOINTS.md), [RUBRIC](RUBRIC.md), [RULES](RULES.md), [SUBMISSION](SUBMISSION.md).

## CP1 — Cài đặt và baseline

- [x] Môi trường Python 3.12.0 và Pipecat 1.18.0 đã có; import pipeline và dựng các service offline được kiểm thử.
- [x] Cấu hình agent bằng `.env`, không track file chứa key.
- [x] Xác nhận OpenRouter và Cartesia qua API thật; chọn voice tiếng Việt từ danh sách Cartesia. TTS tiếng Việt trả HTTP 200 và WAV hợp lệ (smoke test, không thay thế phiên người dùng).
- [x] Thay Deepgram lỗi HTTP 401 bằng **Cartesia STT / ink-whisper**, dùng chung key TTS; kiểm tra online thành công.
- [x] Người dùng xác nhận đã nói thử thành công; transcript thật `b943235f` ghi hai câu STT, hai tool và ba mẫu latency. Đây là phiên balanced thử tự do, chưa đủ bài baseline 5 câu.
- [x] Chạy baseline bằng micro đủ 5 chủ đề (6 lượt gồm hỏi lại), session 2eb614f5; đã ghi lỗi hotline, tên Zumba và câu STT thiếu cuối.

## CP2 — Domain và kiến thức có nguồn

- [x] Thay FAQ mô phỏng bằng **20 mục** có nguồn gốc từ **5 trang chính thức**.
- [x] Ghi URL, ngày truy cập, giới hạn và manifest trong [SOURCES](knowledge/SOURCES.md).
- [x] Đổi tên, lời chào, persona sang Elite Fitness; nêu đây là bản demo học tập.
- [x] Thay tool lịch giả bằng tra danh bạ **11 CLB** từ nguồn thật.
- [x] Lưu bản FitLife mô phỏng để tham khảo, không sử dụng trong pipeline chính.
- [x] Bổ sung cách nói tiếng Việt và [24 câu dễ đọc](docs/VOICE_QUESTIONS.md), cùng đáp án/thứ tự bản gốc; sửa hotline bị hiểu nhầm thành tên CLB. Phiên sau sửa fd7fdf50 đã có đủ 24 chủ đề và lỗi còn lại được ghi rõ.

## CP3 — Đánh giá retrieval

- [x] Có **24 câu** diễn đạt khác heading: **20 trong phạm vi + 4 ngoài phạm vi**, gồm câu không dấu và văn nói.
- [x] Chạy eval thật, lưu kết quả kiểm tra và sửa nhầm Zumba/RPM bằng heading rõ nghĩa.
- [x] Xác nhận eval thực tế đạt **24/24 = 100%**, vượt ngưỡng ≥ 80%.

## CP4 — Tuning có đo lường

- [x] Triển khai `run --profile baseline|balanced|fast`; không sửa API key hay provider khi đổi profile.
- [x] Ghi cấu hình phiên, kết quả tool và latency vào JSONL không chứa key.
- [x] Xuất thống kê trung bình/p90 và bảng Markdown bằng `latency --table`.
- [x] Hỏi cùng 5 chủ đề trong mỗi profile: **17 lượt voice thật**, gồm 2 lượt hỏi lại; metadata xác nhận đúng 3 cấu hình.
- [x] Điền bảng latency/chất lượng và chọn balanced; tách lần hỏi đầu với lượt hỏi lại; 0 bot interrupted trong log, chưa có audio để đếm VAD cắt câu. Xem [TUNING_RESULTS](docs/TUNING_RESULTS.md).

## CP5 — Đánh giá end-to-end và nộp

- [x] Chuẩn bị bảng đánh giá đủ 24 câu, kịch bản demo và hướng dẫn đo trong [VOICE_TEST_RUNBOOK](docs/VOICE_TEST_RUNBOOK.md).
- [x] Khai báo Codex và công cụ AI đã sử dụng trong báo cáo.
- [x] Đã có phiên balanced vi-aliases-v1 fd7fdf50 đủ toàn bộ 24 chủ đề; thay bảng chấm tạm 5 câu bằng phiên đầy đủ, giữ riêng lịch sử.
- [x] Chấm đủ 24 câu từ transcript: 18/24 đạt đầy đủ sau hỏi lại, 16/24 ở phản hồi đầu; 14/20 trong phạm vi và 4/4 ngoài phạm vi. Ghi rõ 6 câu chưa đạt và 3 câu thêm nội dung ngoài KB, không sửa kết quả thành toàn đúng.
- [x] Đã kiểm tra video MP4 93,533 giây: âm thanh có lời giới thiệu/câu hỏi và lời bot, có trả lời đúng hotline, từ chối giá vàng, ngắt lời nhóm lớp học rồi trả câu mới; log demo a5ba1bd9 xác nhận interrupted=true.
- [x] Dán link Drive thật vào `report/README.md`; truy cập không đăng nhập HTTP 200, hiển thị trang video.
- [ ] CI trên GitHub xanh sau khi commit/push và tự nộp repo lên LMS.

## Nâng cao

- [x] B: `get_club_info` đọc JSON danh bạ có nguồn; test tìm không dấu, thành phố, file lỗi, log callback.
- [x] C: observer latency + CLI thống kê, kiểm thử duplicate frame và dữ liệu đo không hợp lệ.
- [x] D: im lặng nhắc một lần, lần hai kết thúc; có config và unit test.
- [x] B/C có tool danh bạ thật và latency thật trong phiên fd7fdf50, kèm số đo tuning; hai tập mẫu tách riêng, không coi là thí nghiệm trước/sau có kiểm soát.
- [ ] D còn thiếu video/quan sát lời chào kết thúc im lặng lần hai; đã thấy một câu nhắc queued=true.

## Nguyên tắc hoàn thành

Không đánh dấu đạt CP1/CP4/CP5 chỉ vì unit test xanh. Không tạo transcript, số latency, link
video hoặc kết luận chất lượng chưa đo. Những ô bằng chứng còn thiếu được giữ `TODO` trong
tài liệu; `submission-check` phải tiếp tục báo chưa sẵn sàng nộp cho đến khi có dữ liệu thật.

## Kết quả kiểm tra cuối

Đã chạy lại sau bản sửa cuối ngày 12/12/2026:

| Kiểm tra | Kết quả |
| --- | --- |
| Ruff | Pass, không có lỗi |
| pytest | **101 passed**, 2 cảnh báo deprecation từ Pipecat/Silero; sau bản vi-aliases-v1 |
| Retrieval eval | **24/24 = 100%** |
| Bộ câu dễ nói | **24/24 retrieval** trên eval/voice_questions.json, cùng đáp án/thứ tự bản gốc; chưa tính là micro sau sửa |
| Server local /client | HTTP 200, HTML; server chạy profile balanced ở localhost:7860 |
| Cartesia TTS tiếng Việt | HTTP 200, WAV header hợp lệ, 42.318 byte; không lưu audio vào repo |
| OpenRouter / Cartesia auth | API xác nhận key hợp lệ |
| STT thay Deepgram | Cartesia ink-whisper, batch HTTP 200 và WebSocket nhận đúng toàn bộ câu tổng hợp tiếng Việt; không cần key mới |
| Phiên micro đầu tiên | Người dùng xác nhận thành công; session b943235f, 2 câu STT, 3 mẫu latency: avg 2.698s, p90 3.569s; có 1 assistant interrupted=true |
| Tuning 3 cấu hình | Đủ 5 chủ đề/profile; 17 lượt gồm hỏi lại; balanced đạt nội dung 5/5 ngay lần đầu, avg 2.862s/p90 3.225s |
| Đánh giá đầy đủ 24 câu | fd7fdf50: 18/24 đạt sau hỏi lại, 16/24 ngay phản hồi đầu; 4/4 từ chối đúng; 32 mẫu latency avg 2.307s/p90 3.310s |
| .env và log | .env không bị git track; .env/log được gitignore |
| Video demo | Drive truy cập không đăng nhập HTTP 200; 93,533 giây, H.264/AAC; đã kiểm tra nội dung đúng/từ chối/ngắt lời và lời nói hai phía |
| submission-check | **7/7 mục đạt — Sẵn sàng nộp bài**; đã chạy lại sau khi bổ sung video |

Rà soát cuối sau video: Ruff sạch, **101 test đạt** (2 cảnh báo deprecation từ dependency),
submission-check **7/7 đạt**, git diff --check không có lỗi nội dung. Video/audio/ảnh kiểm tra
nằm trong logs/ và đã xác nhận được gitignore. Chưa commit/push hoặc nộp LMS.
