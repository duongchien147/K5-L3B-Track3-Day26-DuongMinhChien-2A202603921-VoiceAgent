"""Curated, sourced data for the LAB; run from any directory, without API calls.

Facts were checked against the official website on 2026-12-12. This script does
not refresh prices; re-check SOURCES.md before changing the recorded date.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE_URLS = {
    "S1": "https://elitefitness.com.vn/membership/",
    "S2": "https://elitefitness.com.vn/class/",
    "S3": "https://elitefitness.com.vn/personal-training/",
    "S4": "https://elitefitness.com.vn/wellness/",
    "S5": "https://elitefitness.com.vn/club/",
}

# source ID, heading, faithful summary, independently worded retrieval query
FACTS = [
    (
        "S5", "Số điện thoại hotline tổng đài Elite Fitness là gì?",
        "Hotline được website Elite Fitness công bố là 1900 9091.",
        "mình muốn gọi tổng đài Elite thì bấm số nào",
    ),
    (
        "S5", "Hệ thống Elite Fitness có câu lạc bộ ở những thành phố nào?",
        "Danh sách câu lạc bộ trên website có các khu vực Hà Nội, Đà Nẵng, Hạ Long và Vinh.",
        "Elite có chi nhánh ở những thành phố nào vậy",
    ),
    (
        "S5", "Địa chỉ câu lạc bộ Elite Fitness Xuân Diệu ở đâu?",
        "Elite Fitness Xuân Diệu ở 51 Xuân Diệu, Tây Hồ, Hà Nội. "
        "Số điện thoại câu lạc bộ là 02473020888.",
        "cho mình xin địa chỉ phòng tập Xuân Diệu",
    ),
    (
        "S5", "Địa chỉ câu lạc bộ Elite Fitness Bà Triệu ở đâu?",
        "Elite Fitness Bà Triệu ở tầng 6, tháp C, Vincom Center, 191 Bà Triệu, Hà Nội. "
        "Số điện thoại là 02439749191.",
        "phòng tập bà triệu nằm tầng mấy",
    ),
    (
        "S5", "Địa chỉ câu lạc bộ Elite Fitness Đà Nẵng ở đâu?",
        "Elite Fitness Đà Nẵng ở tầng 7, Vĩnh Trung Plaza B, 255–257 Hùng Vương, Đà Nẵng. "
        "Số điện thoại là 02367308088.",
        "o da nang thi phong tap nam cho nao",
    ),
    (
        "S5", "Địa chỉ câu lạc bộ Elite Fitness Vinh City ở đâu?",
        "Elite Fitness Vinh City ở tầng 3 và 4 tòa nhà City Hub, số 01 Lê Hồng Phong, Vinh. "
        "Số điện thoại là 02387308899.",
        "mình ở Vinh tìm phòng tập City Hub",
    ),
    (
        "S1", "Giá gói Diamond Passport một tháng bao nhiêu tiền?",
        "Bảng giá công khai ghi Diamond Passport 1 là ba triệu đồng cho một tháng. "
        "Đây là giá được đọc ngày 12 tháng 12 năm 2026; hãy liên hệ câu lạc bộ để xác nhận "
        "điều kiện và giá hiện hành.",
        "Diamond Passport tập một tháng tốn bao nhiêu",
    ),
    (
        "S1", "Giá gói Diamond Passport mười hai tháng một năm bao nhiêu?",
        "Bảng giá công khai ghi Diamond Passport 12 là mười bốn triệu đồng cho mười hai tháng. "
        "Giá được đọc ngày 12 tháng 12 năm 2026; cần xác nhận lại với câu lạc bộ trước khi mua.",
        "Diamond Passport cả năm giá thế nào",
    ),
    (
        "S1", "Giá gói Platinum mười hai tháng một năm bao nhiêu?",
        "Bảng giá công khai ghi Platinum 12 là mười ba triệu đồng cho mười hai tháng. "
        "Đây là dòng Platinum thông thường, không phải dòng có hậu tố MT hoặc AT; "
        "cần xác nhận giá và điều kiện với câu lạc bộ.",
        "thẻ Platinum một năm hết bao nhiêu tiền",
    ),
    (
        "S1", "Giá gói Only Gym mười hai tháng một năm bao nhiêu?",
        "Bảng giá công khai ghi Only Gym 12 là mười một triệu bảy trăm nghìn đồng "
        "cho mười hai tháng. Đây là dòng Only Gym thông thường, không phải MT hoặc AT; "
        "cần liên hệ câu lạc bộ để xác nhận giá hiện hành.",
        "Only Gym mua mười hai tháng giá bao nhiêu",
    ),
    (
        "S2", "Elite Fitness có những nhóm lớp học nào?",
        "Trang lớp học phân nhóm Les Mills, Pilates, E-class, Zumba và Yoga. "
        "Lịch giờ học cụ thể cần xem lịch do câu lạc bộ công bố; tài liệu này không "
        "cung cấp thời khóa biểu trực tiếp.",
        "bên Elite có các loại lớp học gì",
    ),
    (
        "S2", "Lớp Zumba nhảy theo nhạc gì và tập thế nào?",
        "Zumba là khiêu vũ thể thao kết hợp động tác thể dục trên nền nhạc Latinh. "
        "Trang chính thức mô tả bài tập từ cơ bản đến nâng cao cho nhiều đối tượng.",
        "Zumba nhảy theo nhạc gì thế",
    ),
    (
        "S2", "Pilates Mat là gì và cường độ tập thế nào?",
        "Pilates Mat được mô tả là tập luyện cường độ nhẹ, giúp tăng sức mạnh cơ bắp, "
        "cải thiện tư thế và độ linh hoạt của cơ thể.",
        "mình muốn hỏi Pilates Mat có nhẹ không",
    ),
    (
        "S2", "Pilates Reformer hướng đến mục tiêu gì?",
        "Trang lớp học mô tả Pilates Reformer hướng đến tăng sự rắn chắc và giảm mỡ "
        "thông qua duy trì cơ bắp và tăng trao đổi chất.",
        "Pilates Reformer được giới thiệu có tác dụng gì",
    ),
    (
        "S2", "Người mới bắt đầu học Yoga có lớp Yoga Orientation không?",
        "Yoga Orientation là lớp định hướng dành cho người mới. Lớp giúp làm quen "
        "tư thế cơ bản, kỹ thuật thở và nền tảng luyện tập yoga an toàn.",
        "mới học yoga thì có lớp định hướng không",
    ),
    (
        "S3", "Huấn luyện viên cá nhân PT có thiết kế lộ trình riêng không?",
        "Trang huấn luyện viên cá nhân giới thiệu lộ trình tập luyện cá nhân hóa "
        "cùng đội ngũ huấn luyện viên đồng hành. Nguồn này không công bố đơn giá một buổi PT.",
        "thuê PT có được thiết kế lộ trình cá nhân hóa không",
    ),
    (
        "S4", "Bể bơi hồ bơi bốn mùa Elite Fitness sử dụng công nghệ gì?",
        "Trang Wellness giới thiệu bể bơi bốn mùa sử dụng nước muối khoáng. "
        "Nguồn này không cung cấp giờ mở cửa hoặc xác nhận mọi câu lạc bộ đều có bể bơi.",
        "ho boi bon mua dung nuoc gi",
    ),
    (
        "S4", "Elite Fitness có khu vực xông hơi không?",
        "Trang Wellness giới thiệu khu vực xông hơi tiêu chuẩn cao cấp với hệ thống hiện đại. "
        "Khi chọn địa điểm, hãy xác nhận tiện ích cụ thể với câu lạc bộ.",
        "Elite có dịch vụ xông hơi không bạn",
    ),
    (
        "S2", "Có lớp Kid Yoga cho trẻ em không?",
        "Kid Yoga là lớp yoga dành cho trẻ em, được giới thiệu giúp phát triển thể chất, "
        "tập trung và sự tự tin. Nguồn không nêu độ tuổi tối thiểu hay mức phí riêng.",
        "trẻ em có lớp Kid Yoga không",
    ),
    (
        "S2", "Les Mills RPM là lớp đạp xe trong nhà hay ngoài trời?",
        "Les Mills RPM là lớp đạp xe trong nhà theo nhạc. "
        "Lớp mô phỏng đường bằng, leo dốc và nước rút.",
        "RPM có phải đạp xe trong nhà theo nhạc không",
    ),
]

# Optional voice-friendly variants. Original eval questions remain unchanged so
# previously recorded experiments retain their original test set.
VOICE_QUESTIONS = [
    "Tôi muốn gọi tổng đài của trung tâm này, số bao nhiêu?",
    "Trung tâm này có câu lạc bộ ở những thành phố nào?",
    "Địa chỉ phòng tập Xuân Diệu ở đâu?",
    "Phòng tập Bà Triệu nằm tầng mấy?",
    "Ở Đà Nẵng thì phòng tập nằm chỗ nào?",
    "Cho tôi địa chỉ phòng tập ở Vinh.",
    "Gói kim cương một tháng giá bao nhiêu?",
    "Gói kim cương một năm giá bao nhiêu?",
    "Gói bạch kim một năm giá bao nhiêu?",
    "Gói chỉ tập thể hình một năm giá bao nhiêu?",
    "Trung tâm này có những nhóm lớp học nào?",
    "Lớp zum ba nhảy theo nhạc gì?",
    "Lớp pi la tét trên thảm có nhẹ không?",
    "Lớp pi la tét dùng máy được giới thiệu có tác dụng gì?",
    "Người mới học yoga có lớp định hướng không?",
    "Huấn luyện viên cá nhân có thiết kế lộ trình riêng không?",
    "Hồ bơi bốn mùa dùng nước gì?",
    "Trung tâm có dịch vụ xông hơi không?",
    "Trẻ em có lớp yoga riêng không?",
    "Lớp đạp xe trong nhà có tập theo nhạc không?",
    "Giá vàng hôm nay bao nhiêu?",
    "Thời tiết Hà Nội ngày mai có mưa không?",
    "Điểm chuẩn ngành công nghệ thông tin năm nay là bao nhiêu?",
    "Cách nấu phở bò gia truyền ngon nhất là gì?",
]

CLUBS = [
    ("Elite Active Hồ Gươm", "Hà Nội",
     "Tầng 5 Hồ Gươm Plaza, 110 Trần Phú, Hà Đông", "02473055858"),
    ("Elite Active Long Biên", "Hà Nội",
     "Tầng 2, tòa N03 Berriver Long Biên, số 390 Nguyễn Văn Cừ", "02473026696"),
    ("Elite Fitness Thăng Long", "Hà Nội",
     "Tầng 3, Toà A Thăng Long Number1, số 1 Đại Lộ Thăng Long, Hà Nội", "02473066655"),
    ("Elite Fitness Xuân Thủy", "Hà Nội",
     "Tầng 4, TTTM The Loop, 241 Xuân Thuỷ-Dịch Vọng Hậu, Cầu Giấy, Hà Nội", "02437886688"),
    ("Elite Fitness Phạm Ngọc Thạch", "Hà Nội",
     "Tầng 7 Vincom Center, số 2 Phạm Ngọc Thạch, Hà Nội", "02473079898"),
    ("Elite Fitness Nguyễn Chí Thanh", "Hà Nội",
     "Tầng 6 ROX Tower 54A Nguyễn Chí Thanh, Hà Nội", "02473078889"),
    ("Elite Fitness Bà Triệu", "Hà Nội",
     "Tầng 6, Tháp C, Vincom Center, 191 Bà Triệu, Hà Nội", "02439749191"),
    ("Elite Fitness Xuân Diệu", "Hà Nội", "51 Xuân Diệu, Tây Hồ, Hà Nội", "02473020888"),
    ("Elite Fitness Đà Nẵng", "Đà Nẵng",
     "Tầng 7, Vĩnh Trung Plaza B, 255 - 257 Hùng Vương, Đà Nẵng", "02367308088"),
    ("Elite Active Hạ Long", "Hạ Long",
     "Tầng 3 Vincom Plaza Hạ Long, Khu Cột Đồng Hồ, P. Bạch Đằng, TP Hạ Long", "02033841166"),
    ("Elite Fitness Vinh City", "Vinh",
     "Tầng 3+4 tòa nhà City Hub, số 01 Lê Hồng Phong, Vinh", "02387308899"),
]


def write_json(relative: str, value: object) -> None:
    (ROOT / relative).write_text(
        json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def main() -> None:
    intro = (
        "# Elite Fitness — Hỏi đáp từ nguồn công khai chính thức\n\n"
        "Bộ dữ liệu phục vụ LAB, không phải chatbot chính thức của Elite Fitness. "
        "Nguồn truy cập ngày 12/12/2026 (GMT+7); xem `knowledge/SOURCES.md` và "
        "`knowledge/sources.json`. Không suy diễn chính sách, giờ mở cửa hoặc lịch lớp "
        "chưa được thu thập.\n\n"
    )
    (ROOT / "knowledge/faq.md").write_text(
        intro + "\n\n".join(
            f"## {question}\n{answer}\n\nNguồn: {sid} — {SOURCE_URLS[sid]}"
            for sid, question, answer, _ in FACTS
        ) + "\n", encoding="utf-8",
    )
    cases = [{"question": query, "expect": q} for _, q, _, query in FACTS]
    cases.extend({"question": q, "expect": None} for q in [
        "giá vàng SJC hôm nay bao nhiêu", "thời tiết Hà Nội ngày mai có mưa không",
        "điểm chuẩn ngành công nghệ thông tin năm nay", "cách nấu phở bò gia truyền ngon nhất",
    ])
    write_json("eval/questions.json", cases)
    write_json("eval/voice_questions.json", [
        {"question": spoken, "expect": case["expect"]}
        for spoken, case in zip(VOICE_QUESTIONS, cases, strict=True)
    ])
    write_json("knowledge/clubs.json", {
        "source_url": SOURCE_URLS["S5"],
        "hotline": "1900 9091",
        "retrieved_at": "2026-12-12T18:32:33+07:00",
        "clubs": [
            dict(zip(("name", "city", "address", "phone"), row, strict=True)) for row in CLUBS
        ],
    })
    # Retain response checksums and timestamps recorded during the actual fetch.
    path = ROOT / "knowledge/sources.json"
    records = json.loads(path.read_text(encoding="utf-8"))
    titles = ["Hội viên", "Lớp học", "Huấn luyện viên cá nhân", "Wellness", "Câu lạc bộ"]
    for record, title in zip(records, titles, strict=True):
        record["title"] = title
    write_json("knowledge/sources.json", records)
    print("Prepared 20 sourced FAQ entries, 24 eval cases, 11 club records.")


if __name__ == "__main__":
    main()
