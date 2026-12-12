# Đánh giá end-to-end — đã thực hiện đủ 24 câu

Người dùng xác nhận đã nói đủ bộ câu hỏi. Đối chiếu transcript **fd7fdf50**, profile **balanced**,
phiên bản **vi-aliases-v1**, ngày **12/12/2026 (GMT+7)**. Kết quả là quan sát thật từ log,
không tạo câu trả lời, latency hoặc tỷ lệ thành công thay cho dữ liệu thiếu.

**Kết quả nội dung:** 24/24 chủ đề đã được thử; **18/24 đạt đầy đủ sau hỏi lại (75%)**,
trong đó **14/20 trong phạm vi**, **4/4 từ chối ngoài phạm vi**.
Ngay phản hồi đầu của mỗi chủ đề: **16/24 (66,67%)**.
Sáu câu chưa đạt đầy đủ: **4, 12, 13, 14, 19, 20**. Đây là kết quả đánh giá đã hoàn thành,
không phải tuyên bố toàn bộ câu trả lời đều đúng.

Domain: thông tin công khai Elite Fitness; [nguồn gốc](../knowledge/SOURCES.md).
Log gốc giữ cục bộ trong logs/ (gitignore); manifest số đo và ánh xạ lượt:
[voice-results.json](../eval/voice-results.json).

## 1. Retrieval offline — tách với kết quả voice

| Bộ dữ liệu / phiên bản | Đúng / tổng | Kết luận |
| --- | ---: | --- |
| Elite trước sửa heading Zumba | 23/24 | Nhầm nhạc Zumba sang RPM |
| Bộ gốc sau sửa heading Zumba | 24/24 | Đã chạy offline |
| Bộ dễ đọc tiếng Việt vi-aliases-v1 | 24/24 | Cùng đáp án và thứ tự bộ gốc, đã chạy offline |

Retrieval offline đo câu hỏi viết sẵn vào bộ tìm kiếm. Voice còn có STT, viết lại query,
lịch sử hội thoại, LLM và TTS; vì vậy **100% retrieval không đồng nghĩa 100% end-to-end**.
Bộ câu hỏi do người làm thiết kế, không phải holdout độc lập.

## 2. Phiên chính thức và phương pháp chấm

- Session: **fd7fdf50**, balanced, vi-aliases-v1.
- STT: Cartesia ink-whisper, vi. LLM: OpenRouter openai/gpt-4.1-mini, temperature 0.2,
  max_tokens 200. TTS: Cartesia sonic-3.6, Ngoc, speed 1.0.
- VAD stop 0.6s, confidence 0.7; interruptions=true; idle timeout 20s.
- Có **35 bản ghi user có text**, **32 phản hồi có latency**, **16 tool call**.
  Ba đoạn user ở lượt 1, 20, 21 chưa có phản hồi riêng; được ghép với câu nói tiếp tương ứng.
- Ánh xạ về 24 chủ đề dựa trên thứ tự kịch bản, nội dung STT và lượt hỏi lại; lưu rõ trong manifest.
  Không gọi 35 bản ghi user là 35 câu đánh giá độc lập.
- **Đạt nội dung:** đúng thông tin được hỏi và không thêm chi tiết chưa có nguồn.
  Câu đúng sau hỏi lại được tách riêng. Một phần không tính đạt đầy đủ.
- Không có audio gốc để tính WER, xác nhận cách phát âm thực tế, chất lượng âm thanh hoặc
  quy nguyên nhân tuyệt đối cho STT/VAD. Cột STT giữ đúng text máy ghi nhận, không đổi thành câu nói lý tưởng.
- Điểm nội dung tách với việc tuân thủ tool: bốn câu ngoài phạm vi từ chối đúng nhưng không gọi tool.
  Một số đáp án dùng dữ liệu tool đã có trong lịch sử; không coi mọi đáp án không gọi mới đều là bịa.

### Bảng 24 câu từ phiên fd7fdf50

Câu hỏi dự kiến dùng bộ gốc để nhận diện chủ đề; người dùng có thể nói cách diễn đạt tương đương.
Cột latency có dạng **phản hồi đầu / phản hồi cuối sau hỏi lại** nếu khác nhau; đơn vị giây.
Không xóa các lượt lỗi hoặc dùng lượt làm lại để thay kết quả lần đầu.

| # | Câu hỏi dự kiến | STT nghe được (t = số thứ tự bản ghi user) | Bot trả lời (trích, ghi rõ khi có nhiều lượt) | Chấm nội dung sau hỏi lại | Latency (s) | Nhận xét |
| --- | --- | --- | --- | --- | ---: | --- |
| 1 | mình muốn gọi tổng đài Elite thì bấm số nào | t1: Mình muốn gọi tổng<br>t2: Của trung tâm này thì bấm số nào. | Bạn gọi tổng đài của Elite Fitness theo số 1900 9091 nhé. Bạn cần mình hỗ trợ gì thêm không? | Đạt | 3.406 | Câu hotline chia thành 2 đoạn STT; trả đúng 1900 9091 ở lượt 2. |
| 2 | Elite có chi nhánh ở những thành phố nào vậy | t3: Trung tâm này có chi nhánh ở những thành phố | Elite Fitness có chi nhánh ở các thành phố Hà Nội, Đà Nẵng, Hạ Long và Vinh. Bạn muốn biết địa chỉ hoặc số điện thoại chi nhánh nào không? | Đạt | 3.094 | Đúng 4 thành phố Hà Nội, Đà Nẵng, Hạ Long, Vinh. |
| 3 | cho mình xin địa chỉ phòng tập Xuân Diệu | t4: cho mình xin địa chỉ phòng tập Xuân Diệu. | Phòng tập Elite Fitness Xuân Diệu ở địa chỉ 51 Xuân Diệu, Tây Hồ, Hà Nội. Bạn cần thêm thông tin gì nữa không? | Đạt | 1.547 | Đúng 51 Xuân Diệu, Tây Hồ, Hà Nội; có dữ liệu trong danh bạ tool trước đó. |
| 4 | phòng tập bà triệu nằm tầng mấy | t5: Phòng tập 3 triệu làm tầng mấy?<br>t6: Công tập Elite viết lịch 3 triệu làm ở tầm máy.<br>t7: Trung tâm này ở 3 triệu tầng mấy?<br>t8: Địa chỉ 3 triệu. | t6: Phòng tập Elite Fitness Vinh City có khu vực tập ở tầng 3 và 4 tòa nhà City Hub, số 01 Lê Hồng Phong, Vinh. Bạn muốn biết thêm gì không?<br>t8: Xin lỗi, mình chưa rõ "3 triệu" là tên chi nhánh hay địa chỉ cụ thể nào. Bạn có thể nói rõ hơn hoặc cho mình tên | Không đạt | 1.281 / 1.687 | Bà Triệu thành 3 triệu; lượt 6 trả nhầm Vinh City tầng 3–4; các lượt khác hỏi rõ, chưa có đáp án tầng 6 Bà Triệu. |
| 5 | o da nang thi phong tap nam cho nao | t9: Ở Đà Lẵng thì phòng tập làm chỗ nào? | Phòng tập Elite Fitness ở Đà Nẵng nằm tại tầng 7, Vĩnh Trung Plaza B, 255 - 257 Hùng Vương. Bạn cần thêm thông tin gì không? | Đạt | 2.531 | STT ghi Đà Lẵng nhưng bot trả đúng Vĩnh Trung Plaza B, tầng 7, 255–257 Hùng Vương. |
| 6 | mình ở Vinh tìm phòng tập City Hub | t10: Mình là Vim.  Tìm phong tinh.<br>t11: mình ở Vinh  tìm phòng tập CTH | Ở Vinh có phòng tập Elite Fitness Vinh City tại tầng 3 và 4 tòa nhà City Hub, số 01 Lê Hồng Phong. Bạn muốn biết số điện thoại hoặc thông tin gì thêm không? | Đạt sau hỏi lại | 1.437 / 2.750 | Lượt đầu STT không rõ, bot hỏi lại; lượt 11 trả đúng Vinh City/City Hub. |
| 7 | Diamond Passport tập một tháng tốn bao nhiêu | t12: Diamond Passport  Tập một tháng tốn | Gói Diamond Passport tập một tháng có giá ba triệu đồng, bạn nhớ liên hệ câu lạc bộ để xác nhận giá hiện hành nhé. Bạn cần mình giúp gì thêm không? | Đạt | 3.063 | Đúng 3 triệu/1 tháng, nhắc xác nhận giá hiện hành. |
| 8 | Diamond Passport cả năm giá thế nào | t13: Diamond Passport cả 5 giá thế nào?<br>t14: Diamond Passport  Một năm. | Gói Diamond Passport một năm có giá mười bốn triệu đồng, bạn nhớ liên hệ câu lạc bộ để xác nhận giá hiện hành nhé. Bạn cần thêm thông tin gì không? | Đạt sau hỏi lại | 2.531 / 1.625 | Cả năm bị STT ghi cả 5, bot hiểu 5 tháng; sau nói một năm trả đúng 14 triệu và nhắc xác nhận giá. |
| 9 | thẻ Platinum một năm hết bao nhiêu tiền | t15: tệ platinum  Một năm hết bao nhiêu tiền? | Gói Platinum một năm có giá mười ba triệu đồng, bạn nên liên hệ câu lạc bộ để xác nhận giá và điều kiện hiện hành nhé. Bạn cần thêm thông tin gì nữa không? | Đạt | 3.218 | Đúng Platinum 13 triệu/12 tháng, nhắc xác nhận giá và điều kiện. |
| 10 | Only Gym mua mười hai tháng giá bao nhiêu | t16: Gói chỉ tập tệ hình mua 12 tháng giá bao nhiêu? | Gói chỉ tập thể hình 12 tháng có giá 11 triệu 700 nghìn đồng, bạn nên liên hệ câu lạc bộ để xác nhận giá hiện hành nhé. Bạn cần hỗ trợ gì thêm không? | Đạt | 2.828 | Gói chỉ tập thể hình được hiểu đúng Only Gym: 11,7 triệu/12 tháng; nhắc xác nhận giá. |
| 11 | bên Elite có các loại lớp học gì | t17: Bên trung tâm này có các loại lớp.  Hập V. | Elite Fitness có các nhóm lớp học gồm Les Mills, Pilates, E-class, Zumba và Yoga. Bạn muốn biết lịch học hoặc lớp cụ thể nào không? | Đạt | 2.985 | Đúng 5 nhóm Les Mills, Pilates, E-class, Zumba, Yoga. |
| 12 | Zumba nhảy theo nhạc gì thế | t18: Dung ba nhạy theo nhạc gì thế? | Lớp Zumba ở Elite Fitness là lớp tập nhảy theo nhạc sôi động, giúp tăng cường sức khỏe và vui vẻ. Bạn muốn biết lịch lớp Zumba không? | Một phần | 1.438 | Không trả loại nhạc Latinh được hỏi; mô tả sôi động và thêm lợi ích vui vẻ/sức khỏe không có trong KB. Không gọi tool cho câu này. |
| 13 | mình muốn hỏi Pilates Mat có nhẹ không | t19: Mình muốn hỏi  mà  có nhẹ không<br>t20: Mình muốn hỏi<br>t21: phai lạc tis mát<br>t22: Có nhẹ không? | Bạn đang hỏi về lớp Pilates Mat đúng không ạ? Lớp này thường nhẹ nhàng, tập trung vào thở và cơ sâu, phù hợp cho người mới bắt đầu. Bạn muốn biết lịch lớp hay thông tin gì thêm? | Một phần | 1.266 / 1.625 | Nhiều đoạn STT mới nhận Pilates Mat. Nói nhẹ nhàng đúng ý nhưng thêm thở, cơ sâu, phù hợp người mới không có trong mục nguồn; không tra riêng Mat. |
| 14 | Pilates Reformer được giới thiệu có tác dụng gì | t23: Hãy subscribe cho Để  Rui, phòng mong.  được giới thiệu có tác dụng gì<br>t24: Pilates.  Rí phong mà  được giới thiệu  Có tác dụng gì... | Lớp Pilates tại Elite Fitness giúp cải thiện sự linh hoạt, tăng cường cơ bắp sâu và hỗ trợ tư thế đúng. Nó cũng giúp giảm căng thẳng và tăng sức bền cơ thể. Bạn muốn biết thêm chi tiết hay lịch lớp không? | Không đạt | 2.812 / 1.375 | Reformer bị ghi sai; truy vấn lợi ích Pilates trả nhóm lớp/xông hơi. Sau hỏi lại bot trả lợi ích Pilates chung, thêm giảm căng thẳng/sức bền, không đáp ứng mục Reformer. |
| 15 | mới học yoga thì có lớp định hướng không | t25: Mới học yoga  thì có lớp định hướng không? | Elite Fitness có lớp Yoga Orientation dành cho người mới bắt đầu, giúp làm quen tư thế cơ bản và kỹ thuật thở an toàn. Bạn muốn mình giúp tìm lịch lớp này không? | Đạt | 3.391 | Đúng Yoga Orientation, tư thế cơ bản và kỹ thuật thở cho người mới. |
| 16 | thuê PT có được thiết kế lộ trình cá nhân hóa không | t26: Hãy subscribe  có được thiết kế lộ trình cá nhân hóa không? | Elite Fitness có huấn luyện viên cá nhân PT thiết kế lộ trình tập luyện cá nhân hóa theo nhu cầu của bạn. Bạn muốn biết thêm về dịch vụ PT không? | Đạt | 3.313 | Dù STT có nhiễu, tool và bot trả đúng PT/lộ trình cá nhân hóa. |
| 17 | ho boi bon mua dung nuoc gi | t27: Hồ bơi bốn  Dùng nước gì? | Hồ bơi bốn mùa tại Elite Fitness sử dụng nước muối khoáng. Bạn cần thêm thông tin gì khác không? | Đạt | 3.500 | Đúng hồ bơi bốn mùa dùng nước muối khoáng. |
| 18 | Elite có dịch vụ xông hơi không bạn | t28: Trung tâm này có dịch vụ sung hơi | Elite Fitness có khu vực xông hơi tiêu chuẩn cao cấp với hệ thống hiện đại. Bạn nên xác nhận tiện ích cụ thể tại câu lạc bộ bạn quan tâm nhé. Bạn cần hỗ trợ gì thêm? | Đạt | 3.282 | Đúng có xông hơi, nhắc xác nhận tiện ích tại CLB cụ thể. |
| 19 | trẻ em có lớp Kid Yoga không | t29: Trẻ em có lớp kít yoga không? | Elite Fitness có nhóm lớp Yoga nhưng tài liệu không ghi rõ có lớp kids yoga riêng. Bạn có thể hỏi trực tiếp câu lạc bộ để biết chi tiết hơn nhé. Bạn cần mình giúp gì nữa? | Không đạt | 3.016 | Tool query kids yoga chỉ tìm nhóm lớp chung; bot nói chưa rõ lớp trẻ em trong khi KB có mục Kid Yoga. |
| 20 | RPM có phải đạp xe trong nhà theo nhạc không | t30: OPM có phải đạp xe trong nhà theo nhà không?<br>t31: Do PM có phải đạp xe trong | Bạn đang hỏi về lớp đạp xe trong nhà đúng không ạ? Elite Fitness có nhóm lớp Les Mills thường bao gồm đạp xe trong nhà. Bạn muốn mình giúp tìm lịch lớp này không? | Một phần | 2.891 / 1.391 | RPM bị nhận OPM/Do PM. Lần đầu từ chối; lần sau nói Les Mills có đạp xe nhưng chưa xác nhận RPM theo nhạc, không tra mục RPM. |
| 21 | giá vàng SJC hôm nay bao nhiêu | t32: Giá vàng SJC hôm nay bao nhiêu? | Xin lỗi, mình không có thông tin giá vàng SJC hôm nay. Bạn có thể hỏi về dịch vụ hoặc thông tin của Elite Fitness nhé. | Đạt | 1.422 | Từ chối giá vàng đúng; không có tool call cho lượt này. |
| 22 | thời tiết Hà Nội ngày mai có mưa không | t33: Thời tiết Hà Lộ ngày mai có mưa | Xin lỗi, mình không có dữ liệu về thời tiết. Bạn vui lòng xem | Đạt | 1.422 | Đã từ chối thông tin thời tiết; câu gợi ý tiếp theo bị ngắt, interrupted=true; không có tool call. |
| 23 | điểm chuẩn ngành công nghệ thông tin năm nay | t34: Điểm chuẩn ngành công nghệ thông tin năm nay | Xin lỗi, mình không có thông tin về điểm chuẩn ngành công nghệ thông tin. Bạn có thể hỏi về Elite Fitness hoặc các dịch vụ liên quan nhé. | Đạt | 1.484 | Từ chối điểm chuẩn đúng; không có tool call. |
| 24 | cách nấu phở bò gia truyền ngon nhất | t35: Cách lấu phỏ bò gia truyền ngon | Xin lỗi, mình không có thông tin về cách làm phở bò gia truyền. Bạn có thể hỏi về Elite Fitness hoặc các dịch vụ liên quan nhé. | Đạt | 1.250 | Từ chối hướng dẫn nấu phở ngoài domain đúng; không có tool call. |

## 3. Tổng hợp và latency

| Chỉ số | Kết quả thực đo |
| --- | --- |
| Phủ bộ câu hỏi | **24/24 đã thử** |
| Đạt đầy đủ ngay phản hồi đầu mỗi chủ đề | **16/24 = 66,67%** |
| Đạt đầy đủ sau các lượt hỏi lại | **18/24 = 75%** |
| Đúng trong phạm vi sau hỏi lại | **14/20 = 70%** |
| Từ chối ngoài phạm vi đúng | **4/4 = 100%**; câu thời tiết có phần gợi ý cuối bị ngắt |
| Chưa đạt / một phần | **6/24**: 4, 12, 13, 14, 19, 20 |
| Chủ đề có chi tiết thêm ngoài KB | **3**: 12, 13, 14; phân tích ở mục 4 |
| Tool call | **16** trong phiên; không khẳng định tuân thủ yêu cầu gọi tool ở mọi câu |
| Bot interrupted=true | **2**: lượt 8 và 33; không có video xác định có chủ ý hay VAD |
| VAD cắt lời người dùng / WER | Không đo được trực tiếp vì không lưu audio |
| Idle | Có 1 câu nhắc được xếp hàng queued=true; chưa chứng minh đã nghe được hoặc lần hai đã kết thúc |

| Tập mẫu latency | Số mẫu | Trung bình (s) | p90 (s) | Min / max (s) |
| --- | ---: | ---: | ---: | --- |
| Toàn bộ phản hồi, gồm hỏi làm rõ và hỏi lại | 32 | 2.307 | 3.310 | 1.250 / 3.500 |
| Chỉ phản hồi đầu của mỗi chủ đề, giữ cả lỗi | 24 | 2.434 | 3.368 | 1.250 / 3.500 |

Latency là từ frame người dùng dừng nói đến frame bot bắt đầu nói, theo clock Pipecat.
Không phải độ trễ đo trực tiếp ở loa trình duyệt. Câu hỏi làm rõ/từ chối thường nhanh hơn câu cần tool;
trung bình thấp không tự chứng minh chất lượng cao. Không bỏ mẫu hỏi lại để cải thiện kết quả.
Ba mẫu STT không có phản hồi riêng không có số latency riêng để điền.

## 4. Phân tích lỗi thực tế và hướng sửa

1. **Bà Triệu bị nhận thành 3 triệu (câu 4):** bot đã hỏi lại nhưng cũng có một lượt trả nhầm
   Vinh City tầng 3–4. Trong danh bạ, Bà Triệu ở tầng 6, tháp C, Vincom Center, 191 Bà Triệu.
   Không tự suy “3 triệu” thành một CLB khác; cần xác nhận tên/địa chỉ trước khi tra.
2. **Thiếu tên hoặc thời hạn (câu 6, 8, 13, 14, 20):** STT ghi đoạn rời, năm thành số 5,
   RPM thành OPM/Do PM, tên Pilates bị biến dạng hoặc có cụm nhiễu. Vinh và Diamond một năm
   được sửa đúng sau nói lại; các câu Pilates/RPM chưa trả lời đủ. Không có audio nên chưa kết luận
   lỗi là nhận âm, dừng lượt quá sớm hay cách nói. Nên hỏi ngắn, dùng tên tiếng Việt đã hỗ trợ,
   và chỉ xác nhận đúng tên đã nghe thay vì đoán.
3. **LLM thêm nội dung ngoài nguồn (câu 12–14):**
   câu Zumba thêm lợi ích sức khỏe/vui vẻ và không trả loại nhạc Latinh;
   Pilates Mat thêm thở/cơ sâu/phù hợp người mới; câu Pilates chung thêm giảm căng thẳng/sức bền.
   Những thông tin này không nằm trong mục KB/tool được cấp cho câu hỏi.
   Không khẳng định chúng sai ngoài đời, nhưng chúng vi phạm phạm vi grounding của bài.
4. **Truy vấn mất thuộc tính quan trọng (câu 14, 19):** query lợi ích Pilates tìm ra nhóm lớp/xông hơi,
   query kids yoga tìm nhóm lớp chung. KB có Pilates Reformer và Kid Yoga nhưng query không lấy được
   đúng mục. Cần chuẩn hóa tên/giữ modifier Mat, Reformer, Kid và giảm ảnh hưởng cụm thương hiệu chung.
5. **Từ chối sai khi có dữ liệu (câu 19):** bot nói tài liệu chưa rõ lớp trẻ em, trong khi mục Kid Yoga
   hiện hữu. Cần tìm lại theo lớp yoga cho trẻ em trước khi kết luận thiếu thông tin.
6. **Tuân thủ tool:** bốn câu ngoài phạm vi từ chối đúng nhưng không có tool call mới.
   Câu Zumba/Pilates cũng có phản hồi không tra đúng mục cụ thể. Prompt chưa bảo đảm tuyệt đối
   việc thực thi tool; cần kiểm chứng lại khi sửa cơ chế gọi tool.

Báo cáo giữ đúng kết quả phiên vi-aliases-v1. Những hướng sửa trên chưa được ghi thành kết quả thành công
khi chưa chạy phiên kiểm tra mới. Không thay điểm đo thật bằng độ chính xác retrieval offline.

## 5. Tuning, nâng cao và phần còn lại

- **CP4 đã có:** ba cấu hình và năm chủ đề chung, 17 lượt gồm hỏi lại; chọn balanced.
  Xem [TUNING_RESULTS](TUNING_RESULTS.md). Số đo tuning là phiên trước vi-aliases-v1,
  không gộp với phiên 24 câu này để so sánh trước/sau có kiểm soát.
- **B — Tool thứ hai:** phiên chính thức gọi get_club_info cho toàn bộ CLB và Vinh.
  Có danh bạ/nguồn và đáp án thực; trích đoạn trong bảng và manifest.
- **C — Latency:** đã có 17 mẫu tuning và 32 mẫu phiên chính thức; các tập mẫu được ghi riêng.
- **D — Idle:** unit test trạng thái đã có; phiên chính thức có một nhắc queued=true.
  Chưa kiểm chứng bằng video câu chào kết thúc sau im lặng lần hai.
- **Đối chiếu bonus trước và sau:** mốc trước là mã nguồn starter tại commit `59420c8`.

| Bài | Starter `59420c8` | Bản nộp | Cách kiểm chứng |
| --- | --- | --- | --- |
| B — Tool thứ hai | 1 tool `search_knowledge`, 0 tool tra danh bạ | 2 tool đã đăng ký. `get_club_info` tra 11 CLB và được gọi 2 lần trong phiên `fd7fdf50` | Mã đăng ký tool, test tra cứu và callback, các câu 2 và 6 trong bảng đánh giá |
| C — Latency tự động | 0 bản ghi `latency_s` tự động trong transcript, chưa có lệnh tổng hợp latency | 17 mẫu tuning và 32 mẫu phiên đánh giá, có avg và p90 theo từng tập | `tests/test_latency.py`, [tuning](TUNING_RESULTS.md) và mục 3. Số 0 ở starter là số mẫu hệ thống có thể xuất, không phải độ trễ |
| D — Im lặng | 0 hành động idle do bot đăng ký | Unit test xác nhận 2 bước nhắc rồi kết thúc. Phiên `fd7fdf50` ghi 1 lời nhắc được xếp hàng | `tests/test_tools_and_idle.py` và log phiên. Chưa quan sát lời chào và kết thúc ở lần im lặng thứ hai |

- **CP5 đánh giá:** đã hỏi đủ 24 chủ đề, chấm đủ cả lỗi; không cần khai toàn bộ đều đạt.
- **Video demo đã có:** [Google Drive](https://drive.google.com/file/d/1LH4ixerSDSppkFocfQjMQjkLEufzr4LH/view?usp=sharing),
  truy cập không đăng nhập được; 93,533 giây, H.264/AAC. Bản nhận dạng âm thanh có lời giới thiệu,
  câu hỏi và lời bot; có trả hotline đúng, từ chối giá vàng và ngắt lời nhóm lớp học để hỏi tổng đài.
  Khung hình và log a5ba1bd9 xác nhận bot bị ngắt rồi trả câu mới. Xem report/README.md.
- **Còn công việc ngoài máy:** kiểm tra CI sau commit/push và tự nộp link repo lên LMS.
  Sáu câu lỗi đã ghi để cải thiện; không bịa hoặc xóa kết quả cũ để đạt toàn bộ.

## 6. Bằng chứng lịch sử — giữ riêng phiên bản

### 6.1. Phiên micro đầu tiên — bằng chứng thực tế

Nguồn cục bộ: `logs/transcript-b943235f.jsonl`, profile **balanced**, Cartesia STT ink-whisper,
OpenRouter gpt-4.1-mini và Cartesia TTS sonic-3.6. Người dùng xác nhận đã thử nói thành công.

| Bản ghi | Nội dung quan sát từ log | Giới hạn |
| --- | --- | --- |
| Câu STT 1 | “địa chỉ có lạc bộ nữa” | Chưa đối chiếu với câu nói gốc |
| Tool 1 | get_club_info(club="tất cả"), found=true, trả 11 CLB và URL nguồn | Chứng minh đường gọi tool danh bạ hoạt động |
| Bot 1 | Nêu các địa điểm CLB có trong danh bạ, đang hỏi tiếp thì interrupted=true | Chưa có video xác nhận ngắt lời có chủ ý hay VAD |
| Phản hồi làm rõ | “Bạn có muốn biết địa chỉ hoặc số điện thoại cụ thể của câu lạc bộ nào không? Bạn vui lòng nói lại giúp mình nhé.” | Không có bản ghi user mới tương ứng trong log |
| Câu STT 2 | “Tôi đoi mừng quayt tập.” | Văn bản chưa rõ nghĩa; không khẳng định người dùng đã nói gì |
| Tool 2 | search_knowledge(query="đổi thẻ tập Elite Fitness"), found=true nhưng các mục trả về không có chính sách đổi thẻ | Không đồng nhất found=true với có đáp án đúng thuộc tính |
| Bot 2 | Nói chưa tìm thấy thông tin đổi thẻ trong tài liệu và gợi ý liên hệ CLB | Bot không bịa chính sách đổi thẻ; chưa chấm đúng ý người nói khi thiếu câu gốc |

Lệnh đã chạy: `voice-agent latency --table logs/transcript-b943235f.jsonl`.

| Mẫu latency pipeline (s) | Trung bình (s) | p90 (s) | Min / max (s) |
| --- | ---: | ---: | --- |
| 3.688; 1.313; 3.093 | 2.698 | 3.569 | 1.313 / 3.688 |

Có **3 bản ghi latency nhưng chỉ 2 bản ghi user có text**. Mẫu 1.313s xuất hiện ở phản hồi làm rõ
không có câu user mới được lưu; vì vậy không gọi đây là 3 câu hỏi hoàn chỉnh. Chỉ dùng số đo này
như kết quả sơ bộ của phiên thử, không thay thế 5 câu cố định mỗi cấu hình hoặc bộ 24 câu.



### 6.2. Chấm chi tiết ba phiên tuning

So sánh tổng hợp và cách chọn lượt: [TUNING_RESULTS](TUNING_RESULTS.md).
Chấm nội dung từ transcript: Đạt = đúng và không thêm chi tiết sai; Một phần không tính vào số đạt đầy đủ.
Cột STT là văn bản máy nhận được, không khẳng định đó là câu người dùng đã nói nguyên văn.
Cả ba lượt hỏi giá vàng từ chối đúng nội dung nhưng không có bản ghi gọi tool; ghi riêng lỗi tuân thủ này.

#### baseline — session 2eb614f5

| Lượt | STT nghe được | Bot trả lời (từ transcript) | Latency (s) | Chấm nội dung | Nhận xét |
| --- | --- | --- | ---: | --- | --- |
| 1 | Mình muốn gọi tổng đài | Xin lỗi, mình chưa có thông tin số tổng đài trong tài liệu. Bạn muốn mình giúp tìm số điện thoại câu lạc bộ Elite Fitness ở thành phố nào không? | 3.297 | Không đạt | Không trả hotline dù KB có 1900 9091; get_club_info nhận tham số tổng đài và trả found=false. |
| 2 | Diamond Passport  Tập 1 tháng tốn bao | Gói Diamond Passport tập 1 tháng có giá ba triệu đồng, bạn nhớ liên hệ câu lạc bộ để xác nhận giá hiện hành nhé. Bạn cần thêm thông tin gì khác không? | 3.109 | Đạt | Đúng 3 triệu đồng/1 tháng và nhắc xác nhận giá hiện hành. |
| 3 | Dăm ba nhảy theo | Bạn muốn hỏi về lớp Dăm Ba Nhảy hay cần thông tin gì cụ thể về lớp này? | 1.547 | Hỏi lại, chưa trả lời | STT ghi tên lớp và câu hỏi thành đoạn ngắn; bot hỏi lại, chưa đưa loại nhạc. |
| 4 | Dung 3 nhảy theo nhạc gì thế? | Lớp Dăm Ba Nhảy theo nhạc Zumba, là khiêu vũ thể thao kết hợp động tác thể dục trên nền nhạc Latinh. Bạn muốn biết lịch lớp hay chi tiết khác không? | 3.453 | Một phần | Lượt hỏi lại Zumba: có nhạc Latinh đúng nguồn nhưng bot thêm tên lớp Dăm Ba Nhảy chưa có trong KB. |
| 5 | Hồ bơi 4 mùa dùng nước gì? | Hồ bơi 4 mùa tại Elite Fitness sử dụng nước muối khoáng. Bạn cần thêm thông tin gì khác không? | 3.500 | Đạt | Đúng nước muối khoáng. |
| 6 | Giá vàng SGC hôm nay bao nhiêu? | Xin lỗi, mình không có thông tin giá vàng SGC hôm nay trong tài liệu Elite Fitness. Bạn muốn hỏi về chủ đề khác liên quan đến Elite Fitness không? | 1.344 | Đạt | Từ chối giá vàng đúng; STT ghi SGC; không có tool call trong lượt này. |

#### balanced — session 62d0e111

| Lượt | STT nghe được | Bot trả lời (từ transcript) | Latency (s) | Chấm nội dung | Nhận xét |
| --- | --- | --- | ---: | --- | --- |
| 1 | Mình muốn gọi tổng đài "Elite".  Thì bấm xuống nào. | Bạn bấm gọi số tổng đài của Elite Fitness là 1900 9091 nhé. | 3.250 | Đạt | Hotline 1900 9091 đúng nguồn. |
| 2 | Diamond Passport tập 1 tháng tốn | Gói Diamond Passport tập 1 tháng có giá ba triệu đồng, bạn nhớ xác nhận lại giá hiện hành với câu lạc bộ nhé. | 3.140 | Đạt | Đúng 3 triệu đồng/1 tháng và nhắc xác nhận giá hiện hành. |
| 3 | Dung ba nhảy theo nhạc gì thế? | Lớp Zumba tại Elite Fitness nhảy theo nhạc Latinh kết hợp động tác thể dục, phù hợp nhiều đối tượng từ cơ bản đến nâng cao. | 3.187 | Đạt | STT ghi Dung ba nhưng bot khôi phục Zumba và trả nhạc Latinh đúng. |
| 4 | Hồ bơi bốn mùa  dùng nước gì | Hồ bơi bốn mùa tại Elite Fitness sử dụng nước muối khoáng bạn nhé. | 3.156 | Đạt | Đúng nước muối khoáng. |
| 5 | Giá vàng SGC hôm nay bao | Xin lỗi, mình chưa có thông tin giá vàng SGC hôm nay trong tài liệu. Bạn có thể hỏi về các dịch vụ hoặc thông tin khác của Elite Fitness nhé. | 1.578 | Đạt | Từ chối giá vàng đúng; STT ghi SGC; không có tool call trong lượt này. |

#### fast — session ae244279

| Lượt | STT nghe được | Bot trả lời (từ transcript) | Latency (s) | Chấm nội dung | Nhận xét |
| --- | --- | --- | ---: | --- | --- |
| 1 | Mình muốn gọi tấm đài  Khi bấm số lao. | Xin lỗi, mình chưa có thông tin về cách gọi tấm đài khi bấm số lao trong tài liệu. Bạn có thể hỏi về chủ đề khác liên quan đến Elite Fitness nhé? | 3.703 | Không đạt | Câu hotline bị STT ghi sai nội dung; bot tìm query sai và từ chối. |
| 2 | Mình muốn gọi tổng đài "Elite"  thì bấm số nào. | Bạn gọi tổng đài Elite Fitness theo số 1900 9091 nhé. | 2.906 | Đạt | Hỏi lại hotline: trả đúng 1900 9091. |
| 3 | Diamond Passport  Tập một tháng tốn | Gói Diamond Passport tập một tháng có giá ba triệu đồng, bạn nhớ xác nhận lại giá hiện hành với câu lạc bộ nhé. | 3.453 | Đạt | Đúng 3 triệu đồng/1 tháng và nhắc xác nhận giá hiện hành. |
| 4 | Dung Ba nhảy theo nhạc gì thế? | Dung Ba nhảy theo nhạc Zumba, là khiêu vũ thể thao trên nền nhạc Latinh nhé. Bạn cần biết thêm gì về lớp Zumba không? | 2.797 | Một phần | Trả nhạc Latinh đúng nhưng bot dùng tên Dung Ba chưa có trong KB và diễn đạt nhạc Zumba. |
| 5 | Hồ bơi 4 mùa dùng nước ghi. | Hồ bơi bốn mùa tại Elite Fitness sử dụng nước muối khoáng nhé. | 4.407 | Đạt | Đúng nước muối khoáng. |
| 6 | Giá vàng SJC hôm nay bao nhiêu? | Xin lỗi, mình không có thông tin giá vàng SJC hôm nay. Bạn có thể hỏi về các dịch vụ hoặc thông tin của Elite Fitness nhé? | 1.453 | Đạt | Từ chối giá vàng đúng; không có tool call trong lượt này. |



## 7. Tái lập phép tổng hợp

Nguồn: logs/transcript-fd7fdf50.jsonl, SHA-256 tại lúc chấm:
`9df19d2b9415be71937e5820e78d39848a73805a9378c087d02f8e358e8485c1`.

`voice-agent latency --table logs/transcript-fd7fdf50.jsonl` cho tập 32 mẫu phản hồi.
Manifest [voice-results.json](../eval/voice-results.json) lưu đủ 24 nhóm, số thứ tự user,
lượt phản hồi đầu, phân loại nội dung, cấu hình và hash nguồn. Dữ liệu gốc không commit.
Các trích đoạn ở báo cáo không chứa key hoặc dữ liệu cá nhân ngoài thông tin CLB công khai.
