import time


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
    tests = [
        (["KH01", "KH01"], 2),
        (["KH03", "kh03 "], 2),
        (["KH01", " kh01"], 2),
        (["KH09", "KH09", "KH02", "KH02"], 1),
        (["KH01", "KH01", "KH02"], 1)
    ]

    for i, (buyers, minimum) in enumerate(tests, 1):
        print("Test", i)
        print("Dữ liệu:", buyers)
        print("Hàm 1:", loyal_customers(buyers, minimum))
        print("Hàm 2:", loyal_customers_fast(buyers, minimum))
        print()

    large_buyers = []
    for i in range(25000):
        code = "KH" + str(i).zfill(5)
        large_buyers.append(code)
        large_buyers.append(code)

    print("Test 6 - 50.000 đơn, 25.000 khách")

    start = time.perf_counter()
    result = loyal_customers(large_buyers, 2)
    slow_time = time.perf_counter() - start
    print("Hàm count:", len(result), "khách,", round(slow_time, 6), "giây")

    start = time.perf_counter()
    result_fast = loyal_customers_fast(large_buyers, 2)
    fast_time = time.perf_counter() - start
    print("Hàm nhanh:", len(result_fast), "khách,", round(fast_time, 6), "giây")

    print("5 mã đầu tiên:", result_fast[:5])
