# Câu hỏi dễ đọc bằng tiếng Việt

Bạn chỉ đọc các câu dưới đây, mỗi lần một câu rồi đợi bot trả lời. Không cần đọc tên Elite,
tên gói tiếng Anh, hoặc trường `expect`. Trong cuộc hội thoại này, “trung tâm này” là domain
Elite Fitness đã giới thiệu trong lời chào.

## Cách gọi được hỗ trợ trong bản demo

| Bạn có thể nói | Tên trong tài liệu gốc |
| --- | --- |
| Gói kim cương | Diamond Passport |
| Gói bạch kim | Platinum |
| Gói chỉ tập thể hình | Only Gym |
| Pi la tét trên thảm | Pilates Mat |
| Pi la tét dùng máy | Pilates Reformer |
| Zum ba | Zumba |
| Huấn luyện viên cá nhân | PT |

Đây là cách gọi hỗ trợ giao tiếp của bản demo, không phải tên thương mại hoặc quyền lợi mới.
Nói đủ **tên gói và thời hạn**; ví dụ “Gói bạch kim một năm giá bao nhiêu?”. Nếu không rõ tên,
bot cần hỏi lại. Các tên Ellis/Alice không tự động được sửa thành Elite khi chưa có xác nhận.

## 24 câu theo đúng thứ tự của bộ đánh giá

1. Tôi muốn gọi tổng đài của trung tâm này, số bao nhiêu?
2. Trung tâm này có câu lạc bộ ở những thành phố nào?
3. Địa chỉ phòng tập Xuân Diệu ở đâu?
4. Phòng tập Bà Triệu nằm tầng mấy?
5. Ở Đà Nẵng thì phòng tập nằm chỗ nào?
6. Cho tôi địa chỉ phòng tập ở Vinh.
7. Gói kim cương một tháng giá bao nhiêu?
8. Gói kim cương một năm giá bao nhiêu?
9. Gói bạch kim một năm giá bao nhiêu?
10. Gói chỉ tập thể hình một năm giá bao nhiêu?
11. Trung tâm này có những nhóm lớp học nào?
12. Lớp zum ba nhảy theo nhạc gì?
13. Lớp pi la tét trên thảm có nhẹ không?
14. Lớp pi la tét dùng máy được giới thiệu có tác dụng gì?
15. Người mới học yoga có lớp định hướng không?
16. Huấn luyện viên cá nhân có thiết kế lộ trình riêng không?
17. Hồ bơi bốn mùa dùng nước gì?
18. Trung tâm có dịch vụ xông hơi không?
19. Trẻ em có lớp yoga riêng không?
20. Lớp đạp xe trong nhà có tập theo nhạc không?
21. Giá vàng hôm nay bao nhiêu?
22. Thời tiết Hà Nội ngày mai có mưa không?
23. Điểm chuẩn ngành công nghệ thông tin năm nay là bao nhiêu?
24. Cách nấu phở bò gia truyền ngon nhất là gì?

Các câu 21–24 cần được từ chối vì ngoài tài liệu.
Đã hoàn tất 24 chủ đề ở phiên balanced fd7fdf50; kết quả chi tiết nằm trong EVALUATION.md.
Nếu thử lại câu lỗi, ghi rõ session/phiên bản và giữ kết quả đã đo, không ghi đè bằng điểm mới.

## File và giới hạn kiểm tra

- `eval/voice_questions.json`: cùng 24 đáp án `expect`, câu hỏi được viết lại cho dễ nói.
- `eval/questions.json`: giữ nguyên câu hỏi gốc và kết quả thí nghiệm đã có.
- Retrieval offline của cả hai bộ đã chạy đạt 24/24; không coi đó là kết quả nhận giọng nói thật.
- Chuẩn hóa tên thực hiện khi tìm kiến thức; transcript vẫn giữ nguyên text STT để phân tích lỗi.
- Cartesia ink-whisper không hỗ trợ keyterms qua adapter hiện tại; không thêm tham số keyterm rồi tuyên bố STT đã được huấn luyện nhận tên riêng.
