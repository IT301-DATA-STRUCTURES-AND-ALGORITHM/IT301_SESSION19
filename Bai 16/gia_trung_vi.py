"""Giá trung vị của tuyến từ hai kênh bán vé FUTA: hai giải pháp."""


def median_v1(a, b):
    """Trộn hai list đã sắp xếp để tìm trung vị. O(n + m) thời gian và bộ nhớ."""
    i = 0
    j = 0
    merged = []

    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            merged.append(a[i])
            i += 1
        else:
            merged.append(b[j])
            j += 1

    merged.extend(a[i:])
    merged.extend(b[j:])

    n = len(merged)
    mid = n // 2

    if n % 2 == 1:
        return merged[mid]

    return (merged[mid - 1] + merged[mid]) / 2


def median_v2(a, b):
    """Dùng hai con trỏ tìm đến giữa. O(n + m) thời gian, O(1) bộ nhớ."""
    i = 0
    j = 0
    previous = 0
    current = 0

    n = len(a) + len(b)

    for _ in range(n // 2 + 1):
        previous = current

        if i < len(a) and (j >= len(b) or a[i] <= b[j]):
            current = a[i]
            i += 1
        else:
            current = b[j]
            j += 1

    if n % 2 == 1:
        return current

    return (previous + current) / 2


def median_line(a, b):
    """Hiển thị giá trung vị bằng giải pháp 2. O(n + m) thời gian, O(1) bộ nhớ."""
    if not a and not b:
        return "Không có dữ liệu giá"

    median = median_v2(a, b)

    if median == int(median):
        return f"Giá trung vị: {int(median)} nghìn"

    return f"Giá trung vị: {median:.1f} nghìn"


if __name__ == "__main__":
    app = [250, 260, 290, 310]
    agency = [240, 275, 280]

    print(median_v1(app, agency), median_v2(app, agency), "|", median_line(app, agency))
    print(median_line(app, agency + [300]))
    print(median_line([], [270]), "|", median_line([], []))
    print("Dữ liệu gốc:", app, agency)