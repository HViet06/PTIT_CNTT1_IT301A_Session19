# Phân tích lỗi: kiểm tra bảng xếp hạng chuyến

## 1. Chạy tay mã hiện tại

Bảng A:

| k | Cặp được so | Kết quả |
|---|---|---|
| 0 | FT101 (250) và FT103 (250) | 250 >= 250 là True, báo sai ngay |
 
Bảng một chuyến:

| k | Cặp được so | Kết quả |
|---|---|---|
| 0 | FT102 và phần tử thứ hai không tồn tại | IndexError |

## 2. Lỗi báo sai bảng đúng

Dòng gây lỗi:

```python
if a[1] >= b[1]:
```

Điều kiện `>=` khiến hai chuyến có giá bằng nhau cũng bị xem là sai.

Đặc tả chỉ yêu cầu giá đứng trước lớn hơn giá đứng sau mới sai. Nếu giá bằng nhau thì phải kiểm tra tiếp giờ khởi hành.

## 3. Lỗi IndexError

Dòng gây lỗi:

```python
a, b = ranking[k], ranking[k + 1]
```

Vòng lặp sử dụng `range(len(ranking))`, khiến k chạy đến chỉ số cuối cùng. Khi đó `ranking[k + 1]` vượt giới hạn danh sách.

Máy chủ B và C không gặp lỗi Python vì hàm phát hiện cặp sai và `return` ngay trước khi vòng lặp chạy đến chỉ số cuối cùng.

## 4. Điều kiện còn thiếu

Nếu chỉ đổi `>=` thành `>` thì bảng A không còn bị báo sai, nhưng bảng B cũng không bị phát hiện vì hai chuyến có giá bằng nhau.

Điều kiện còn thiếu là kiểm tra giờ khởi hành khi giá hai chuyến bằng nhau.

Quy tắc đúng:
- Giá chuyến trước lớn hơn giá chuyến sau: sai.
- Giá bằng nhau và giờ chuyến trước muộn hơn chuyến sau: sai.
- Giá và giờ bằng nhau: hợp lệ.

## 5. Điều kiện đúng hai cách

**Cách 1: So sánh tuple**

```python
if (a[1], a[0]) > (b[1], b[0]):
    return "Sai ở vị trí %d: %s đứng trước %s" % (k + 1, a[2], b[2])
```

Tuple so sánh giá trước, nếu giá bằng nhau mới so sánh giờ.

Chạy tay bảng B:

- FT103: (250, "09:15")
- FT101: (250, "05:30")
- (250, "09:15") > (250, "05:30") là True.
- Kết quả: `Sai ở vị trí 1: FT103 đứng trước FT101`.

**Cách 2: If lồng nhau**

```python
if a[1] > b[1]:
    return "Sai ở vị trí %d: %s đứng trước %s" % (k + 1, a[2], b[2])
elif a[1] == b[1] and a[0] > b[0]:
    return "Sai ở vị trí %d: %s đứng trước %s" % (k + 1, a[2], b[2])
```

Chạy tay bảng B:

- Giá FT103 và FT101 đều bằng 250.
- Điều kiện giá lớn hơn không đúng.
- Giá bằng nhau và 09:15 > 05:30 là True.
- Kết quả: `Sai ở vị trí 1: FT103 đứng trước FT101`.

Cả hai cách đều đáp ứng đặc tả.

## 6. Lỗi và loại bảng bị ảnh hưởng

| Loại bảng | Ảnh hưởng |
|---|---|
| Bảng đúng | `>=` khiến hai chuyến cùng giá bị báo sai |
| Bảng sai giờ | Đổi `>=` thành `>` khiến lỗi sai giờ bị bỏ lọt |
| Bảng sai giá | Có thể phát hiện nếu giá trước lớn hơn giá sau |
| Bảng rỗng | Không có phần tử để kiểm tra nhưng lỗi vòng lặp không xử lý đúng giới hạn |
| Bảng một chuyến | Truy cập phần tử ngoài danh sách gây IndexError |

## 7. Độ phức tạp, so với xếp lại

Với n chuyến, số cặp kề nhau tối đa là n - 1.

- Số phép so sánh cặp nhiều nhất: n - 1.
- Độ phức tạp thời gian: O(n).
- Bộ nhớ phụ: O(1).

Nếu dùng `sorted()` để xếp lại rồi so sánh hai danh sách:

- Thời gian: O(n log n).
- Bộ nhớ phụ: O(n) do tạo danh sách đã sắp xếp.
- Không phù hợp bằng cách kiểm tra trực tiếp vì yêu cầu chỉ phát hiện lỗi, không xếp lại bảng.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| `[]` | Đúng thứ tự | Đúng thứ tự |
| `[("07:00", 310, "FT102"), ("07:00", 310, "FT112")]` | Đúng thứ tự | Đúng thứ tự |
| `[("05:30", 250, "FT101"), ("10:00", 275, "FT110"), ("06:30", 290, "FT108"), ("08:00", 280, "FT120")]` | Sai ở vị trí 3: FT108 đứng trước FT120 | Sai ở vị trí 3: FT108 đứng trước FT120 |
| `[("09:15", 250, "FT103"), ("05:30", 250, "FT101")]` | Sai ở vị trí 1: FT103 đứng trước FT101 | Sai ở vị trí 1: FT103 đứng trước FT101 |

Các kết quả sau khi sửa được xác định theo điều kiện so sánh tuple `(giá, giờ)` và kiểm tra từng cặp kề nhau.   