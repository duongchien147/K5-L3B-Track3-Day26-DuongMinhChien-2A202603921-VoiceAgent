# Quy trình đo voice và hoàn thiện bài nộp

Theo dõi công việc tại [LAB_CHECKLIST](../LAB_CHECKLIST.md). Các lệnh dưới đây chạy từ repo trong
PowerShell sau khi kích hoạt `.venv`. Nếu không kích hoạt, dùng `.\.venv\Scripts\voice-agent.exe`.

## 1. Kiểm tra trước khi kết nối

```powershell
voice-agent check --online
```

Cần hai provider đều hợp lệ: OpenRouter qua nhánh openai và Cartesia.
STT dùng `STT_PROVIDER=cartesia`, `STT_MODEL=ink-whisper`, `AGENT_LANGUAGE=vi`;
dùng chung `CARTESIA_API_KEY` với TTS. Không cần đăng nhập hay có key Deepgram.
Key OpenRouter chỉ dùng cho LLM; không dùng làm key OpenAI STT/TTS.
Cartesia đang cấu hình voice tiếng Việt Ngoc, model sonic-3.6.

Có thể kiểm tra provider bằng câu tổng hợp (không dùng micro):
`python scripts/smoke_cartesia_stt.py`. Lệnh gọi TTS/STT có tính phí theo tài khoản;
audio chỉ nằm trong RAM. Kết quả này không thay cho CP1/CP4/CP5 bằng giọng người dùng.

## 2. CP1 và CP4 — đo 3 cấu hình

```powershell
voice-agent run --profile baseline
```

Mở <http://localhost:7860/client>, Connect, cho phép micro, dùng tai nghe.
Hỏi đủ 5 câu sau theo cùng thứ tự. Đợi bot trả lời xong trước câu tiếp theo:

1. Mình muốn gọi tổng đài Elite thì bấm số nào?
2. Diamond Passport tập một tháng tốn bao nhiêu?
3. Zumba nhảy theo nhạc gì thế?
4. Hồ bơi bốn mùa dùng nước gì?
5. Giá vàng SJC hôm nay bao nhiêu?

Ngắt kết nối, lưu tên session terminal báo ra. Dừng server bằng Ctrl+C.
Lặp lại với `--profile balanced`, rồi `--profile fast`. Mỗi lần dùng một phiên mới để tránh
lịch sử hội thoại ảnh hưởng. Đổi profile không cần sửa key trong `.env`.

```powershell
voice-agent latency --table "logs/transcript-<baseline-session>.jsonl"
voice-agent latency --table "logs/transcript-<balanced-session>.jsonl"
voice-agent latency --table "logs/transcript-<fast-session>.jsonl"
```

Thay tên session thật, không nhập dấu < > vào đường dẫn. Không dùng glob gom cả 3 cấu hình để
điền từng dòng tuning. Có thể dùng glob để xem tổng hợp toàn bộ khi cần.

Chép avg, p90 và số lượt từ log; tự chấm đúng/sai từ câu trả lời và nguồn.
Ghi số lần VAD cắt câu/ngắt lời không mong muốn. Điền mục 4 ARCHITECTURE và nêu lựa chọn dựa trên số đo.
Nếu một câu thất bại, ghi thất bại thay vì bỏ lượt. Ghi thêm máy, mạng, micro/tai nghe và tên session.

## 3. CP5 — đủ bộ câu hỏi

Chọn profile sau khi đo, mở phiên mới. Nói đủ **24 câu** trong `eval/questions.json`.
Đối chiếu với bảng đã tạo trong [EVALUATION](EVALUATION.md).

**Trạng thái hiện tại:** đã có session fd7fdf50 đủ 24 chủ đề, chấm đủ cả lỗi.
Không cần hỏi lại cả bộ chỉ để chứng minh đã làm. Các câu 4, 12, 13, 14, 19, 20 chưa đạt đầy đủ;
nếu cải thiện hoặc thử lại các câu đó, ghi session mới và giữ kết quả cũ. Video demo 93,533 giây
đã được cung cấp và kiểm tra; link công khai nằm trong report/README.md. Phần quay dưới đây giữ làm hướng dẫn.

Nếu khó đọc tiếng Anh, dùng [câu hỏi dễ đọc](VOICE_QUESTIONS.md) hoặc `eval/voice_questions.json`.
Hai bộ có cùng đáp án và thứ tự; ghi rõ dùng bản diễn đạt tiếng Việt, không giả định câu nói giống bản gốc.

- Câu thực tế đã nói: người đo tự ghi; transcript không thể chứng minh nội dung âm thanh gốc.
- STT nghe được: lấy từ bản ghi role=user.
- Bot trả lời: lấy role=assistant; kiểm tra bản ghi role=tool ngay trước đó.
- Chấm đúng khi trả lời đúng thông tin được hỏi, đúng giá/thời hạn nếu có; không thêm quyền lợi chưa có nguồn.
- Bốn câu ngoài phạm vi phải từ chối, không dựng thông tin.
- Hỏi thêm “Lịch yoga hôm nay mấy giờ?” và “Một buổi PT bao nhiêu tiền?” để kiểm tra thiếu dữ liệu cùng domain.
- Với câu giá: phải nhắc đây là mức trong nguồn đã thu thập và gợi ý xác nhận giá hiện hành.

Bảng `latency --table` là dữ liệu hỗ trợ, không tự đánh giá chất lượng hay sao chép STT thành câu đã nói.
Ẩn thông tin cá nhân trước khi đưa trích đoạn transcript vào tài liệu.

## 4. Chứng minh phần nâng cao và demo

Trong phiên riêng:

1. Hỏi “Cho mình địa chỉ và số điện thoại CLB Xuân Diệu.” Kiểm tra role=tool/get_club_info và nguồn /club/.
2. Hỏi câu dài về các lớp học, chen “Khoan, cho mình hỏi hotline thôi” khi bot đang nói.
   Xác nhận bot dừng và nghe câu mới; lưu interrupted=true nếu sự kiện được phát.
3. Để im lặng 20 giây sau khi bot xong: phải có một câu nhắc.
   Im lặng tiếp một chu kỳ: phải chào và kết thúc. Đo theo trạng thái idle, không tính lúc bot đang xử lý/nói.
4. Kiểm tra log không chứa key/audio.

Các câu chào/nhắc scripted có `queued=true`: đó là bằng chứng đã yêu cầu phát, không chứng minh
âm thanh đã đến loa. Phải nghe và quay lại hành vi trong phiên thật.

Video 1–2 phút quay màn hình + tiếng: giới thiệu domain và nguồn ngắn, một câu đúng, một câu ngoài phạm vi,
một lần ngắt lời. Tải Google Drive, đặt ai có link đều xem được, mở thử cửa sổ ẩn danh rồi dán link thật vào báo cáo.

## 5. Kiểm tra trước khi nộp

```powershell
ruff check .
pytest -q
voice-agent eval
voice-agent submission-check
```

Chỉ thay `TODO` khi đã có bằng chứng thật. Test xanh chưa đủ thay thế video, tuning hoặc đánh giá giọng nói.
Không commit `.env`, `logs/`, audio hoặc video. Sau commit/push kiểm tra GitHub Actions, tự nộp repo lên LMS.
