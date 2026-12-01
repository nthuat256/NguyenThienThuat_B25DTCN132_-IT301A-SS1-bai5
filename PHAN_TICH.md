# PHÂN TÍCH CODE REVIEW – IT301 SESSION 01 BÀI 15

## 1. Mục tiêu

Kiểm tra hàm AI sinh để tìm khách hàng có ít nhất `min_orders` đơn trong quý. Mã khách phải được chuẩn hóa bằng cách bỏ khoảng trắng đầu/cuối, chuyển thành chữ hoa và kết quả phải được sắp xếp tăng dần. Hai hàm không được thay đổi list đầu vào.

## 2. Kiểm thử mã AI ban đầu

Tôi dự đoán kết quả đúng trước khi chạy hàm AI. Sáu bộ dữ liệu gồm các trường hợp ngưỡng, mã không đồng nhất, thứ tự và dữ liệu lớn.

| STT | Dữ liệu thử | min_orders | Kết quả đúng | Kết quả mã AI ban đầu | Đánh giá |
|---|---|---:|---|---|---|
| 1 | `["KH01", "KH01"]` | 2 | `["KH01"]` | `[]` | Sai: ngưỡng đúng bằng |
| 2 | `["KH03", "kh03 "]` | 2 | `["KH03"]` | `[]` | Sai: chữ thường và khoảng trắng |
| 3 | `["KH01", " kh01"]` | 2 | `["KH01"]` | `[]` | Sai: khoảng trắng đầu và chữ thường |
| 4 | `["KH09", "KH09", "KH02", "KH02"]` | 1 | `["KH02", "KH09"]` | `["KH09", "KH02"]` | Sai: thứ tự kết quả |
| 5 | `["KH01", "KH01", "KH02"]` | 1 | `["KH01", "KH02"]` | `["KH01"]` | Sai: khách KH02 chỉ có đúng 1 đơn |
| 6 | 50.000 đơn, 25.000 mã khách; mỗi mã xuất hiện 2 lần | 2 | 25.000 mã từ KH00000 đến KH24999 | `[]` | Sai: ngưỡng; chạy rất chậm |

Bộ dữ liệu lớn được tạo bằng vòng lặp: mỗi mã `KH00000` đến `KH24999` được thêm vào list hai lần. Kết quả đúng có 25.000 khách.

### Kết quả chạy tay mã AI ban đầu

- Bộ 1: `count("KH01") = 2`; điều kiện `2 > 2` sai nên trả về list rỗng.
- Bộ 2: `"KH03"` và `"kh03 "` được xem là hai chuỗi khác nhau; mỗi chuỗi có count bằng 1.
- Bộ 3: `"KH01"` và `" kh01"` được xem là hai chuỗi khác nhau; mỗi chuỗi có count bằng 1.
- Bộ 4: KH09 được thêm trước KH02 vì hàm giữ thứ tự xuất hiện trong list.
- Bộ 5: KH01 có count bằng 2 nên được thêm; KH02 có count bằng 1, mà điều kiện là `1 > 1` nên không được thêm.
- Bộ 6: mỗi mã có count bằng 2, nhưng điều kiện `2 > 2` sai. Hàm vẫn phải gọi count nhiều lần trên list lớn nên chạy lâu.

## 3. Phân tích từng lỗi

### Lỗi 1 – Dùng sai điều kiện ngưỡng

Dòng gây lỗi trong mã AI:

```python
if buyers.count(b) > min_orders:
```

Nguyên nhân: nghiệp vụ yêu cầu từ `min_orders` đơn trở lên, nghĩa là phải dùng `>=`. Dùng `>` đã loại nhầm khách có đúng số đơn tối thiểu.

Bảng chạy tay với dữ liệu nhỏ nhất:

Dữ liệu: `["KH01", "KH01"]`, `min_orders = 2`.

| Lượt | b | buyers.count(b) | So sánh cũ | Kết quả |
|---|---|---:|---|---|
| 1 | KH01 | 2 | 2 > 2 là False | Không thêm |
| 2 | KH01 | 2 | 2 > 2 là False | Không thêm |

Kết quả cũ: `[]`. Kết quả đúng: `["KH01"]`.

Cách sửa: chuẩn hóa list trước, sau đó dùng `normalized.count(b) >= min_orders`.

### Lỗi 2 – Không chuẩn hóa mã khách

Dòng gây lỗi:

```python
buyers.count(b)
```

Nguyên nhân: Python so sánh chuỗi có phân biệt chữ hoa/chữ thường và khoảng trắng. Vì vậy `"KH03"`, `"kh03 "` và `" kh03"` là các chuỗi khác nhau, dù nghiệp vụ xem chúng là cùng một khách.

Bảng chạy tay với dữ liệu nhỏ nhất:

Dữ liệu: `["KH03", "kh03 "]`, `min_orders = 2`.

| Mã gốc | Sau strip().upper() | Số đơn sau chuẩn hóa |
|---|---|---:|
| KH03 | KH03 | 2 |
| kh03␠ | KH03 | 2 |

Nếu không chuẩn hóa, mỗi mã gốc chỉ có count bằng 1 nên không nhận diện được khách đủ điều kiện.

Cách sửa:

```python
normalized = [b.strip().upper() for b in buyers]
```

### Lỗi 3 – Không sắp xếp kết quả

Dòng gây ra vấn đề:

```python
result.append(b)
```

Nguyên nhân: append giữ thứ tự khách được gặp lần đầu trong dữ liệu đơn hàng. Thứ tự đặt hàng không đảm bảo là thứ tự tăng dần theo mã khách.

Bảng chạy tay với dữ liệu nhỏ nhất:

Dữ liệu: `["KH09", "KH09", "KH02", "KH02"]`, `min_orders = 1`.

| Lượt | b | count(b) | Thao tác | result |
|---|---|---:|---|---|
| 1 | KH09 | 2 | Thêm KH09 | [KH09] |
| 2 | KH09 | 2 | Đã có trong result | [KH09] |
| 3 | KH02 | 2 | Thêm KH02 | [KH09, KH02] |
| 4 | KH02 | 2 | Đã có trong result | [KH09, KH02] |

Kết quả cũ: `["KH09", "KH02"]`. Kết quả đúng: `["KH02", "KH09"]`.

Cách sửa: trả về `sorted(result)`.

### Lỗi 4 – Phân tích sai độ phức tạp

AI ghi thời gian O(n), bộ nhớ phụ O(1), nhưng nhận định này không đúng.

Giả sử có n đơn và n mã khách khác nhau:

- Vòng lặp ngoài chạy n lần.
- Mỗi lần gọi `list.count(b)`, Python phải duyệt list n phần tử để đếm. Tổng số phép so sánh chuỗi của count là n × n = n².
- Trong trường hợp tất cả mã được thêm vào result (ví dụ ngưỡng bằng 0), phép `b not in result` lần lượt kiểm tra 0, 1, 2, ..., n-1 phần tử. Tổng là n(n-1)/2 phép so sánh.

| Thao tác | Số lần so sánh trong trường hợp xấu nhất |
|---|---:|
| n lần gọi count(), mỗi lần quét n phần tử | n² |
| n lần kiểm tra in result | n(n-1)/2 |
| Tổng | (3n² - n)/2 |

Vì vậy thời gian là O(n²). Riêng `count()` đã có độ phức tạp O(n²) khi được gọi trong vòng lặp n lần.

Bộ nhớ phụ là O(n), không phải O(1), vì hàm tạo list chuẩn hóa và list kết quả. Hai list này có thể tăng theo số lượng đơn/khách.

## 4. Nhật ký giữ – sửa – loại bỏ

| Thành phần trong mã AI | Quyết định | Lý do |
|---|---|---|
| Tên hàm `loyal_customers` | Giữ | Giữ giao diện hàm để tệp kiểm tra gọi được |
| Vòng lặp `for` | Giữ | Cách duyệt đơn giản, dễ đọc |
| `buyers.count(b)` | Sửa thành `normalized.count(b)` | Đếm trên mã đã chuẩn hóa |
| Điều kiện `>` | Sửa thành `>=` | Đúng yêu cầu từ min_orders đơn trở lên |
| `b not in result` | Giữ | Không thêm một mã khách nhiều lần |
| `result.append(b)` | Giữ | Thêm khách đủ điều kiện |
| Không chuẩn hóa mã | Loại bỏ | Thay bằng strip() và upper() |
| Không sắp xếp kết quả | Loại bỏ | Thêm sorted(result) |
| Nhận định O(n), O(1) | Loại bỏ | Độ phức tạp thật là O(n²), O(n) |

## 5. Giải pháp thứ hai – Sắp xếp rồi đếm nhóm

Hàm `loyal_customers_fast` thực hiện các bước:

1. Tạo list mới và chuẩn hóa mã khách, không sửa list đầu vào.
2. Sắp xếp list mới. Các mã giống nhau sẽ nằm cạnh nhau.
3. Dùng hai biến chỉ số i và j để tìm đoạn các mã giống nhau liên tiếp.
4. Lấy `j - i` làm số đơn của khách trong nhóm.
5. Nếu số đơn lớn hơn hoặc bằng `min_orders`, thêm mã vào kết quả.
6. Vì list đã sắp xếp, kết quả cũng tự động tăng dần.

Không dùng set, dict hoặc collections.

Độ phức tạp:
- Chuẩn hóa: O(n).
- Sắp xếp: O(n log n).
- Duyệt đếm nhóm: O(n).
- Tổng thời gian: O(n log n).
- Bộ nhớ phụ: O(n), do tạo list chuẩn hóa và list kết quả.

## 6. So sánh hai giải pháp

| Tiêu chí | loyal_customers (count) | loyal_customers_fast (sort và đếm nhóm) |
|---|---|---|
| Thời gian Big-O | O(n²) | O(n log n) |
| Bộ nhớ phụ Big-O | O(n) | O(n) |
| Thời gian đo với 50.000 đơn | 30,734643 giây | 0,016554 giây |
| Độ dễ đọc | Dễ hiểu, ít bước | Nhiều chỉ số i, j hơn |
| Phù hợp 100 đơn | Dùng được, đơn giản | Dùng được |
| Phù hợp 50.000 đơn | Chậm | Phù hợp hơn |

### Cách đo thời gian

Dùng `time.perf_counter()` để đo riêng từng hàm trên cùng dữ liệu 50.000 đơn, gồm 25.000 mã khách, mỗi mã xuất hiện hai lần. Kết quả đo trong môi trường thực hiện bài:

- Hàm dùng count(): 30,734643 giây.
- Hàm sắp xếp và đếm nhóm: 0,016554 giây.

Thời gian có thể khác theo máy và môi trường Python. Khi chạy lại trên máy cá nhân, cần thay số đo bằng kết quả thực tế của máy đó.

## 7. Kiểm chứng sau khi sửa

Cả hai hàm được chạy lại trên sáu bộ dữ liệu ở mục 2. Kết quả mong đợi sau khi sửa:

| STT | Kết quả đúng | loyal_customers | loyal_customers_fast | Đánh giá |
|---|---|---|---|---|
| 1 | [KH01] | [KH01] | [KH01] | Đúng |
| 2 | [KH03] | [KH03] | [KH03] | Đúng |
| 3 | [KH01] | [KH01] | [KH01] | Đúng |
| 4 | [KH02, KH09] | [KH02, KH09] | [KH02, KH09] | Đúng |
| 5 | [KH01, KH02] | [KH01, KH02] | [KH01, KH02] | Đúng |
| 6 | 25.000 mã khách | 25.000 mã khách | 25.000 mã khách | Đúng |

Ngoài ra, hai hàm đều tạo list mới để xử lý nên không thay đổi list đầu vào.

Tệp `kiem_tra.py` gốc được giữ nguyên. Ba kiểm tra ban đầu vẫn đạt sau khi sửa hàm `loyal_customers`.

## 8. Kết luận và lựa chọn

Mã AI ban đầu có ba lỗi nghiệp vụ: điều kiện ngưỡng dùng sai dấu, không chuẩn hóa mã khách và không sắp xếp kết quả. AI cũng đánh giá sai độ phức tạp thời gian và bộ nhớ.

Tôi đã sửa hàm `loyal_customers` theo yêu cầu vẫn sử dụng `count()`, đồng thời viết thêm `loyal_customers_fast` dùng sắp xếp và đếm các nhóm mã liên tiếp.

Tôi chọn `loyal_customers_fast` cho báo cáo quý vì dữ liệu có thể lên tới 50.000 đơn. Hàm này có độ phức tạp O(n log n), cho kết quả đúng và nhanh hơn rõ rệt trên bộ dữ liệu thử.
