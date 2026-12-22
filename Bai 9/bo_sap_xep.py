"""Bộ sắp xếp kết quả tìm chuyến của FUTA: Merge sort ổn định tự viết."""

CRITERIA = {"giá tăng": 2, "giờ sớm": 1, "đánh giá cao": 3}


def normalize(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ thường."""
    return text.strip().lower()


def _merge(left, right, key):
    """Hàm phụ trộn hai list đã sắp xếp tăng theo key, bảo đảm ổn định."""
    result = []
    i = 0
    j = 0
    len_left = len(left)
    len_right = len(right)

    while i < len_left and j < len_right:
        # Dùng "<=" thay vì "<" để bảo đảm tính ổn định:
        # khi key bằng nhau, ưu tiên lấy phần tử ở nửa trái (xuất hiện trước)
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Nối phần còn lại của nửa trái hoặc nửa phải
    while i < len_left:
        result.append(left[i])
        i += 1

    while j < len_right:
        result.append(right[j])
        j += 1

    return result


def merge_sort_by(items, key):
    """Trả list mới gồm các phần tử của items xếp tăng theo key(phần tử); ổn định; không sửa items."""
    n = len(items)
    if n <= 1:
        # Trả về list mới để không bao giờ sửa hoặc trả tham chiếu trực tiếp đến items
        return list(items)

    mid = n // 2
    left = merge_sort_by(items[:mid], key)
    right = merge_sort_by(items[mid:], key)
    return _merge(left, right, key)


def sort_trips(trips, criterion):
    """Xếp list chuyến (mã, giờ, giá, đánh giá) theo tiêu chí; trả list mới hoặc chuỗi thông báo lỗi."""
    normalized = normalize(criterion)
    if normalized not in CRITERIA:
        return f"Tiêu chí không hợp lệ: {normalized}"

    col_index = CRITERIA[normalized]
    if normalized == "đánh giá cao":
        # Đổi dấu điểm đánh giá để xếp giảm dần mà vẫn giữ nguyên tính ổn định
        # (các chuyến bằng điểm giữ đúng thứ tự mở bán, không bị đảo ngược)
        return merge_sort_by(trips, lambda trip: -trip[col_index])

    return merge_sort_by(trips, lambda trip: trip[col_index])


def summary(trips, criterion):
    """Dòng hiển thị: "giá tăng: FT101, FT103, ..." hoặc thông báo lỗi; list rỗng in "Không có chuyến"."""
    normalized = normalize(criterion)
    if normalized not in CRITERIA:
        return f"Tiêu chí không hợp lệ: {normalized}"

    if not trips:
        return "Không có chuyến"

    sorted_trips = sort_trips(trips, normalized)
    codes = ", ".join(trip[0] for trip in sorted_trips)
    return f"{normalized}: {codes}"


if __name__ == "__main__":
    trips = [("FT105", "13:00", 290, 4.6), ("FT101", "05:30", 250, 4.8), ("FT108", "06:30", 290, 4.9),
             ("FT103", "09:15", 250, 4.6), ("FT102", "07:00", 310, 4.8), ("FT110", "10:00", 275, 4.6)]
    for criterion in ("giá tăng", "  Giờ Sớm ", "đánh giá cao", "mới nhất"):
        print(summary(trips, criterion))
    print(summary([], "giá tăng"))
    print("List gốc:", ", ".join(t[0] for t in trips))