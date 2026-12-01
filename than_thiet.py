def loyal_customers(buyers, min_orders):
    normalized = [b.strip().upper() for b in buyers]
    result = []

    for b in normalized:
        if normalized.count(b) >= min_orders and b not in result:
            result.append(b)

    return sorted(result)


def loyal_customers_fast(buyers, min_orders):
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
    buyers = ["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"]

    print("Danh sách đơn:", buyers)
    print("Cách 1:", loyal_customers(buyers, 2))
    print("Cách 2:", loyal_customers_fast(buyers, 2))

    tests = [
        (["KH01", "KH01"], 2),
        (["KH03", "kh03 "], 2),
        (["KH01", " kh01"], 2),
        (["KH09", "KH09", "KH02", "KH02"], 1),
        (["KH01", "KH01", "KH02"], 1),
        (["KH01", "KH01", "KH02", "KH02"], 2)
    ]

    for i, (test_buyers, minimum) in enumerate(tests, 1):
        print("Test", i)
        print("Dữ liệu:", test_buyers)
        print("Hàm 1:", loyal_customers(test_buyers, minimum))
        print("Hàm 2:", loyal_customers_fast(test_buyers, minimum))
        print()

    large_buyers = []
    for i in range(25000):
        code = "KH" + str(i).zfill(5)
        large_buyers.append(code)
        large_buyers.append(code)

    import time

    start = time.perf_counter()
    fast_result = loyal_customers_fast(large_buyers, 2)
    fast_time = time.perf_counter() - start

    print("Số đơn lớn:", len(large_buyers))
    print("Số khách thân thiết:", len(fast_result))
    print("Thời gian hàm nhanh:", round(fast_time, 6), "giây")
