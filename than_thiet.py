"""Báo cáo khách hàng thân thiết của gian hàng Shopee."""


def loyal_customers(buyers, min_orders):
    """Đếm bằng list.count(); chuẩn hóa mã và trả kết quả tăng dần."""
    normalized = [b.strip().upper() for b in buyers]
    result = []
    for b in normalized:
        if b not in result and normalized.count(b) >= min_orders:
            result.append(b)
    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Chuẩn hóa, sắp xếp rồi đếm các nhóm mã liên tiếp."""
    normalized = [b.strip().upper() for b in buyers]
    normalized.sort()

    result = []
    i = 0
    while i < len(normalized):
        j = i + 1
        while j < len(normalized) and normalized[j] == normalized[i]:
            j += 1
        if j - i >= min_orders:
            result.append(normalized[i])
        i = j
    return result


if __name__ == "__main__":
    test_cases = [
        ("đúng ngưỡng", ["KH01", "KH01"], 2),
        ("viết hoa/thường", ["KH03", "KH03", "kh03 ", "kh03 "], 1),
        ("thứ tự mã", ["KH09", "KH09", "KH02", "KH02"], 1),
        ("khoảng trắng hai phía", [" KH01", " KH01", "kh01 ", "kh01 "], 1),
        ("dữ liệu nhiều khách", ["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2),
        ("không đủ ngưỡng", ["KH01", "KH02", "KH03"], 2),
    ]
    for name, buyers, min_orders in test_cases:
        print(name, "->", loyal_customers(buyers, min_orders), "| nhanh:", loyal_customers_fast(buyers, min_orders))
