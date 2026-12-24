
"""Phân trang kết quả tìm chuyến của FUTA."""

KEYS = {
    "giá tăng": lambda t: t[2],
    "giờ sớm": lambda t: t[1],
    "nhiều ghế trống": lambda t: -t[3]
}


def normalize(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ thường."""
    return text.strip().lower()


def page_count(total, size):
    """Số trang cần để hiện total chuyến, mỗi trang size chuyến."""
    # Chia nguyên để làm tròn lên, không sử dụng số thực.
    return (total + size - 1) // size if total > 0 else 0


def get_page(trips, criterion, page, size):
    """Trả danh sách chuỗi thông tin chuyến hoặc thông báo lỗi."""

    # B1: Kiểm tra kích thước trang.
    if size < 1 or size > 50:
        return ["Kích thước trang phải từ 1 đến 50"]

    # B2: Chuẩn hóa và kiểm tra tiêu chí.
    criterion = normalize(criterion)

    if criterion not in KEYS:
        return [f"Tiêu chí không hợp lệ: {criterion}"]

    # B3: Kiểm tra danh sách chuyến.
    if not trips:
        return ["Không có chuyến"]

    # B4: Tính và kiểm tra số trang.
    total = len(trips)
    total_pages = page_count(total, size)

    if page < 1 or page > total_pages:
        return [
            f"Trang {page} không tồn tại (có {total_pages} trang)"
        ]

    # B5: Sắp xếp ổn định, không làm thay đổi list ban đầu.
    sorted_trips = sorted(trips, key=KEYS[criterion])

    # B6: Tính vị trí đầu và cuối của trang.
    start = (page - 1) * size
    end = min(page * size, total)

    # B7: Lấy dữ liệu trang và tạo số thứ tự toàn bảng.
    result = []

    for index, trip in enumerate(sorted_trips[start:end]):
        code, departure, price, seats = trip

        # Số thứ tự tính từ vị trí đầu của trang.
        number = start + index + 1

        result.append(
            f"{number}. {code} {departure} "
            f"{price} nghìn, {seats} ghế"
        )

    return result


if __name__ == "__main__":
    trips = [
        ("FT105", "13:00", 290, 5),
        ("FT101", "05:30", 250, 12),
        ("FT108", "06:30", 290, 12),
        ("FT103", "09:15", 250, 0),
        ("FT102", "07:00", 310, 20),
        ("FT110", "10:00", 275, 12),
        ("FT112", "22:00", 250, 8)
    ]

    for page in (1, 2, 3):
        print(
            "Trang", page, "|",
            " | ".join(get_page(trips, "Giá tăng", page, 3))
        )

    print(" | ".join(get_page(trips, "nhiều ghế trống", 1, 4)))

    print(
        get_page(trips, "giá tăng", 4, 3),
        get_page(trips, "giá tăng", 1, 0)
    )

    print(
        get_page([], "giờ sớm", 1, 5),
        get_page(trips, "rẻ nhất", 1, 5)
    )
