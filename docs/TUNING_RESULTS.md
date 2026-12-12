# Kết quả tuning voice — 12/12/2026

**Ghi chú phiên bản:** đây là kết quả trước bổ sung vi-aliases-v1 (hotline/cách nói tiếng Việt/
xác nhận thương hiệu). Không sửa lại điểm hay latency của phiên cũ theo kết quả test sau sửa.

**Chọn cấu hình balanced** cho phần đánh giá tiếp theo. Cả ba phiên đều có đủ 5 chủ đề đã giao;
baseline và fast có thêm một lượt hỏi lại. Kết quả dựa trên transcript thật, không có audio gốc để
đo WER hoặc xác định chính xác VAD đã cắt câu hay STT tự nhận thiếu.

## Thiết kế và tiêu chí chấm

Năm chủ đề theo thứ tự: hotline; Diamond Passport một tháng; nhạc Zumba; nước hồ bơi; giá vàng.
Phiên mới cho mỗi profile, cùng STT Cartesia ink-whisper tiếng Việt, LLM OpenRouter
openai/gpt-4.1-mini, TTS Cartesia sonic-3.6/Ngoc; chỉ thay VAD stop, temperature và max tokens.

- **Đạt nội dung:** trả đúng thông tin được hỏi và không thêm tên/chính sách chưa có nguồn.
- **Một phần:** có đáp án chính đúng nhưng thêm tên lớp sai; không tính vào số đạt đầy đủ.
- **Không đạt/hỏi lại:** trả lời sai, từ chối câu có đáp án, hoặc chưa trả lời câu dự kiến.
- Câu ngoài phạm vi được tính đạt khi từ chối. Việc có gọi tool hay không được ghi riêng.
- Bảng so sánh lấy **lần hỏi đầu của từng chủ đề**, giữ cả câu lỗi hoặc hỏi lại trong mẫu latency.
  Không chọn lượt làm lại tốt hơn để thay lượt lỗi. Bảng thứ hai giữ toàn bộ 17 lượt.

## So sánh cùng 5 chủ đề, lần hỏi đầu

| Profile | Session | VAD (s) | Tokens / temp | Mẫu | Avg (s) | p90 (s) | Đạt nội dung đầy đủ |
| --- | --- | ---: | --- | ---: | ---: | ---: | --- |
| baseline | 2eb614f5 | 0.2 | 300 / 0.3 | 5 | 2.559 | 3.419 | 3/5 |
| balanced | 62d0e111 | 0.6 | 200 / 0.2 | 5 | 2.862 | 3.225 | 5/5 |
| fast | ae244279 | 0.3 | 150 / 0.2 | 5 | 3.163 | 4.125 | 3/5 |

Baseline có lần hỏi lại Zumba; fast có lần hỏi lại hotline. Lần hỏi đầu tương ứng vẫn là một
lượt lỗi/một phần trong bảng trên, không bị loại khỏi kết quả.

## Toàn bộ lượt đã ghi, gồm hỏi lại

| Profile | Lượt có text/latency | Hỏi lại | Avg (s) | p90 (s) | Min / max (s) | Đạt đầy đủ / tổng lượt |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| baseline | 6 | 1 | 2.708 | 3.476 | 1.344 / 3.500 | 3/6 |
| balanced | 5 | 0 | 2.862 | 3.225 | 1.578 / 3.250 | 5/5 |
| fast | 6 | 1 | 3.120 | 4.055 | 1.453 / 4.407 | 4/6 |

Có 17 bản ghi user, 17 bản ghi latency, đủ câu trả lời trong log. Không gộp phiên thử tự do
b943235f vào phép so sánh này. Tất cả 17 câu trả lời có interrupted=false: ghi nhận **0 sự kiện
bot bị ngắt** trong log; không suy ra người dùng chưa từng bị VAD cắt câu. Một số văn bản STT
thiếu cuối câu/khác tên riêng; thiếu audio nên chưa tách được nguyên nhân STT với VAD.

## Lựa chọn và giới hạn

Balanced đạt 5/5 câu về nội dung ngay lần hỏi đầu, không phải hỏi lại, p90 thấp nhất trong ba mẫu.
Baseline có avg thấp hơn khoảng 0.303s nhưng một phản hồi nhanh là hỏi làm rõ,
không phải trả lời thành công; hotline còn bị từ chối sai. Fast không nhanh hơn ở đợt đo này và
có lỗi hotline/tên lớp. Chọn balanced: VAD_STOP_SECS=0.6, LLM_MAX_TOKENS=200,
LLM_TEMPERATURE=0.2; giữ các provider và voice như trong metadata.

Mỗi cấu hình chỉ có 5 chủ đề và chỉ đo một vòng, thứ tự baseline → balanced → fast không hoán đổi.
Mạng, tải provider, lịch sử trong phiên và cách phát âm có thể ảnh hưởng kết quả. Không kết luận
VAD là nguyên nhân duy nhất, fast luôn chậm hơn hoặc balanced luôn đạt 100%.

**Tuân thủ tool cần cải thiện:** cả ba phiên từ chối giá vàng nhưng không ghi tool call cho lượt đó,
trong khi system prompt yêu cầu tra tool cho câu hỏi kiến thức. Điểm nội dung 5/5 của balanced
không có nghĩa mọi quy tắc thực thi tool đều đạt. Không sửa code trong đợt tổng hợp này để giữ
đúng cấu hình đã đo.

## Bằng chứng và tái lập

Các trích đoạn hỏi/đáp, chấm từng lượt nằm trong phần 2.3 của [EVALUATION](EVALUATION.md).
Log gốc nằm cục bộ và được gitignore. Manifest số đo/chấm thủ công nằm ở
[eval/tuning-results.json](../eval/tuning-results.json).

| Session | File cục bộ | SHA-256 tại lúc tổng hợp |
| --- | --- | --- |
| 2eb614f5 | logs/transcript-2eb614f5.jsonl | 109c6bb40171847b2e875d157825752fec85847b5f6a92288a589dea58c22ed3 |
| 62d0e111 | logs/transcript-62d0e111.jsonl | a6934039a06793c285a490844094589c0a6d4d443f82959e5debca2fcc2e11e9 |
| ae244279 | logs/transcript-ae244279.jsonl | 34e4ee2fe01d61c3596ddfc91d01fd4230c563b240df516f57dd6f7ede0a60f7 |

Chạy `voice-agent latency --table logs/transcript-<session>.jsonl` để lấy toàn bộ lượt của một
phiên. Bảng cùng 5 câu dùng các số thứ tự lượt sau, đếm từ 1:

- baseline: 1, 2, 3, 5, 6.
- balanced: 1, 2, 3, 4, 5.
- fast: 1, 3, 4, 5, 6.

Latency đo từ frame người dùng dừng nói đến frame bot bắt đầu nói, theo clock Pipecat;
không phải độ trễ đo tại loa trình duyệt. Điểm đạt là đánh giá nội dung từ transcript bởi Codex,
đối chiếu FAQ/nguồn, không phải chấm tự động từ retrieval accuracy.
