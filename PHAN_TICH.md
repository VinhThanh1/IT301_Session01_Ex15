# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

xxxx
| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
| --- | --------------------------------------------------------- | ------------------ | -------------------- | --------------------------------------------------------- | ------------------------------------- |
| 1 | `(["KH01", "KH01"], 2)` | `["KH01"]` | `[]` | Sai – dùng `>` thay vì `>=` | `["KH01"] / ["KH01"]` |
| 2 | `(["KH03", "KH03", "kh03 ", "kh03 "], 1)` | `["KH03"]` | `["KH03", "kh03 "]` | Sai – chưa chuẩn hóa | `["KH03"] / ["KH03"]` |
| 3 | `(["KH09", "KH09", "KH02", "KH02"], 1)` | `["KH02", "KH09"]` | `["KH09", "KH02"]` | Sai – không sắp xếp | `["KH02", "KH09"] / ["KH02", "KH09"]` |
| 4 | `([" KH01", " KH01", "kh01 ", "kh01 "], 1)` | `["KH01"]` | `[" KH01", "kh01 "]` | Sai – khoảng trắng và chữ hoa/thường | `["KH01"] / ["KH01"]` |
| 5 | `(["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2)` | `["KH01", "KH03"]` | `[]` | Sai – mã cùng khách bị đếm tách rời; đồng thời sai ngưỡng | `["KH01", "KH03"] / ["KH01", "KH03"]` |
| 6 | `([], 2)` | `[]` | `[]` | Đúng | `[] / []` |

## 2. Các lỗi tìm được

| Lỗi                 | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi                       | Nguyên nhân                                                                         |
| ------------------- | --------------------- | --------------------------------------- | ----------------------------------------------------------------------------------- |
| 1 – sai ngưỡng      | Bộ 1                  | `buyers.count(b) > min_orders`          | Khách có đúng ngưỡng đơn phải được nhận, nên phải dùng `>=`                         |
| 2 – không chuẩn hóa | Bộ 2                  | `buyers.count(b)` và `result.append(b)` | `"KH03"`, `"kh03 "` bị coi là hai mã khác nhau; cần `strip().upper()` trước khi đếm |
| 3 – sai thứ tự      | Bộ 3                  | `result.append(b)` rồi `return result`  | Kết quả giữ thứ tự xuất hiện trong đơn, không được sắp xếp tăng dần                 |

### Chạy tay lỗi 1

Dữ liệu: buyers = ["KH01", "KH01"], min_orders = 2

| Lượt | b    | `buyers.count(b)` | Điều kiện cũ `2 > 2` | Kết quả    |
| ---- | ---- | ----------------: | -------------------- | ---------- |
| 1    | KH01 |                 2 | Sai                  | Không thêm |
| 2    | KH01 |                 2 | Sai                  | Không thêm |

Kết quả AI [], trong khi kết quả đúng là ["KH01"] vì 2 đơn là đạt ngưỡng 2

### Chạy tay lỗi 2

Dữ liệu: buyers = ["KH03", "KH03", "kh03 ", "kh03 "], min_orders = 1

| Mã đang xét | Số lần xuất hiện nguyên văn | Điều kiện cũ `count > 1` | Kết quả cũ |
| ----------- | --------------------------: | ------------------------ | ---------- |
| KH03        |                           2 | Đúng                     | Thêm KH03  |
| kh03        |                           2 | Đúng                     | Thêm kh03  |

Kết quả AI ["KH03", "kh03 "]; kết quả đúng sau chuẩn hóa là ["KH03"]

### Chạy tay lỗi 3

Dữ liệu: buyers = ["KH09", "KH09", "KH02", "KH02"], min_orders = 1

| Lượt | b    | Số lần xuất hiện | Hành động          |
| ---- | ---- | ---------------: | ------------------ |
| 1    | KH09 |                2 | Thêm KH09          |
| 2    | KH09 |                2 | Đã có trong result |
| 3    | KH02 |                2 | Thêm KH02          |
| 4    | KH02 |                2 | Đã có trong result |

## 3. Độ phức tạp thật của mã AI

Số lần so sánh của count() với n đơn của n khách khác nhau: count() được gọi n lần; mỗi lần quét n phần tử và so sánh n phần tử, tổng khoảng n × n = n² phép so sánh

Số lần so sánh của in result: khi n khách đều khác nhau và đều được thêm, các lần tìm lần lượt quét 0, 1, 2, ..., n−1 phần tử; tổng n(n−1)/2, tức O(n²)

Big-O thời gian: O(n²); bộ nhớ phụ thật của mã gốc: O(n) trong trường hợp kết quả có n mã, không phải O(1). Bản sửa giữ count() cũng O(n²), bộ nhớ phụ O(n) do tạo list chuẩn hóa và list kết quả

Thời gian đo với 50.000 đơn: hàm loyal_customers đã sửa 19,409882 giây; hàm loyal_customers_fast 0,015579 giây. Dữ liệu gồm 25.000 mã khách, mỗi mã xuất hiện 2 lần, min_orders = 2. Môi trường đo: Python 3.13.5 (CPython), Linux x86_64, 3 CPU logic được cấp cho môi trường chạy (tên CPU không được hệ thống cung cấp)

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI                   | Quyết định (giữ / sửa / loại bỏ) | Lý do                                                                                        |
| -------------------------------------- | -------------------------------- | -------------------------------------------------------------------------------------------- |
| Vòng lặp `for b in buyers`             | Sửa                              | Duyệt list đã chuẩn hóa để các biến thể mã được xem là một khách                             |
| `buyers.count(b) > min_orders`         | Sửa                              | Vẫn dùng count() theo yêu cầu nhưng đổi thành >= và đếm trên list chuẩn hóa                  |
| `b not in result` và `append`          | Giữ, có điều chỉnh               | Vẫn tránh thêm trùng; chỉ thêm mã đã chuẩn hóa và sắp xếp kết quả sau vòng lặp               |
| Giá trị trả về `result`                | Giữ                              | Vẫn trả về list mã khách thân thiết                                                          |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Loại bỏ                          | Không đúng; count và tìm trong result đều có thể tuyến tính mỗi lượt, result cần O(n) bộ nhớ |

## 5. Giải pháp thứ hai

Ý tưởng:

Chuẩn hóa toàn bộ mã, sắp xếp list chuẩn hóa để các mã giống nhau nằm cạnh nhau, sau đó quét một lần để đếm độ dài từng nhóm. Nếu độ dài nhóm đạt min_orders thì thêm mã đó vào kết quả. Vì list đã sắp xếp nên kết quả tự tăng dần

Mã giả:

1. Tạo list mới gồm các mã đã strip() và upper()
2. Sắp xếp list mới
3. Dùng hai chỉ số i, j để tìm đoạn các mã giống nhau liên tiếp
4. Nếu j - i >= min_orders, thêm mã tại vị trí i vào kết quả
5. Chuyển i = j và tiếp tục đến hết list
6. Trả về kết quả

| Tiêu chí                         | Mã AI đã sửa                              | Giải pháp thứ hai                                          |
| -------------------------------- | ----------------------------------------- | ---------------------------------------------------------- |
| Thời gian (Big-O)                | O(n²)                                     | O(n log n) do sắp xếp, quét nhóm O(n)                      |
| Bộ nhớ phụ (Big-O)               | O(n)                                      | O(n) cho list chuẩn hóa và kết quả                         |
| Thời gian đo với 50.000 đơn      | 19,409882 giây                            | 0,015579 giây                                              |
| Dễ đọc                           | Dễ hiểu vì dùng `count()` trực tiếp       | Dễ đọc nếu hiểu cách sắp xếp rồi quét nhóm                 |
| Phù hợp với 100 đơn / 50.000 đơn | Phù hợp dữ liệu nhỏ; chậm khi dữ liệu lớn | Dùng được cho 100 đơn và phù hợp hơn rõ rệt với 50.000 đơn |

Giải pháp chọn cho báo cáo quý và lý do:
Chọn loyal_customers_fast vì vẫn trả kết quả đúng, không sửa list đầu vào, không dùng set, dict hay collections, và có thời gian O(n log n), phù hợp hơn với 50.000 đơn. Hàm dùng count() được giữ để đối chiếu và minh họa cách làm chậm
