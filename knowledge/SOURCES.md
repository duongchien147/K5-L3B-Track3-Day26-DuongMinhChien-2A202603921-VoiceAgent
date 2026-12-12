# Nguồn dữ liệu — Elite Fitness

Đọc trực tiếp từ website chính thức ngày **12/12/2026**, khoảng **18:32 GMT+7**.
Bộ dữ liệu phục vụ LAB của Dương Minh Chiến; không phải chatbot chính thức và không có
quan hệ đại diện với Elite Fitness. Đây là ảnh chụp tại thời điểm thu thập, không phải dữ liệu live.

| ID | Nguồn gốc | Mục FAQ | Thông tin đã đọc và đối chiếu |
| --- | --- | --- | --- |
| S1 | [Hội viên](https://elitefitness.com.vn/membership/) | 7–10 | Diamond Passport 1: 3.000.000đ/01 tháng; Diamond Passport 12: 14.000.000đ/12 tháng; Platinum 12: 13.000.000đ/12 tháng; Only Gym 12: 11.700.000đ/12 tháng |
| S2 | [Lớp học](https://elitefitness.com.vn/class/) | 11–15, 19–20 | Nhóm Les Mills/Pilates/E-class/Zumba/Yoga; mô tả Zumba, Pilates Mat, Pilates Reformer, Yoga Orientation, Kid Yoga và RPM |
| S3 | [Huấn luyện viên cá nhân](https://elitefitness.com.vn/personal-training/) | 16 | Đội ngũ HLV và lộ trình tập luyện cá nhân hóa; không có đơn giá PT trong nội dung đã đọc |
| S4 | [Wellness](https://elitefitness.com.vn/wellness/) | 17–18 | Bể bơi bốn mùa muối khoáng và khu vực xông hơi |
| S5 | [Danh sách CLB](https://elitefitness.com.vn/club/) | 1–6, `clubs.json` | 11 CLB ở Hà Nội, Đà Nẵng, Hạ Long, Vinh; địa chỉ, số điện thoại từng CLB và hotline 1900 9091 |

## Cách biên soạn và kiểm tra lại

- `faq.md`: 20 câu hỏi được biên soạn lại bằng tiếng Việt cho voice; mỗi câu trả lời có ID nguồn và URL.
- `clubs.json`: chép các trường tên, thành phố, địa chỉ, điện thoại của 11 CLB từ S5; giữ điện thoại dạng chuỗi để không mất số 0 đầu.
- `sources.json`: URL, thời điểm lấy dữ liệu và SHA-256 của **response body HTTP** tại lần thu thập thực tế. Hash dùng đối chiếu bản thu thập, không chứng minh website sẽ giữ nguyên nội dung.
- `scripts/prepare_elite_knowledge.py`: tái tạo bộ dữ liệu đã biên soạn; **không tải lại website** và không được hiểu là tự cập nhật giá.
- Bản nội dung web đọc được được giữ cục bộ trong `logs/research-elite.json` (đã ignore). Không đưa toàn bộ website vào repo.
- Khi cập nhật dữ liệu: mở URL gốc, đối chiếu từng thông tin, cập nhật FAQ/JSON/câu eval cùng ngày truy cập và manifest. Không đổi ngày thu thập nếu chưa kiểm tra lại.

## Giới hạn phải giữ trong câu trả lời

1. Giá là giá niêm yết của đúng dòng thẻ đã ghi. Không quy đổi thành báo giá hiện hành, không suy diễn quyền truy cập CLB, thuế, phí, ưu đãi, hay ý nghĩa MT/AT.
2. Không có giờ mở cửa, lịch lớp theo ngày, giá PT, chính sách chuyển nhượng/hoàn tiền/mất thẻ, hoặc tuổi tối thiểu trong bộ nguồn đã chọn. Bot phải nói chưa có thông tin và gợi ý liên hệ CLB.
3. Mô tả tiện ích toàn hệ thống không chứng minh mọi CLB đều có tiện ích đó. Phải xác nhận địa điểm cụ thể.
4. Mô tả tác dụng bài tập là nội dung giới thiệu của nhà cung cấp; không dùng để chẩn đoán hoặc hứa hẹn hiệu quả sức khỏe.
5. Tên/địa chỉ giữ theo website tại ngày thu thập; không tự sửa địa giới hành chính bằng suy đoán.

## Dữ liệu FitLife cũ

`examples/fitlife-faq.simulated.md`, `examples/fitlife-schedule.simulated.json` giữ bản dữ liệu
mô phỏng ban đầu để không mất phần đã làm. `schedule.json` cũng là dữ liệu legacy mô phỏng;
tool lịch cũ chỉ còn được kiểm thử tương thích, **không đăng ký vào pipeline chạy thật**.
Pipeline hiện dùng `faq.md`, `clubs.json` và hai tool `search_knowledge`, `get_club_info`.
