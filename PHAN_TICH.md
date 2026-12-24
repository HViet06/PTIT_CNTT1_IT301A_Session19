# Phân tích và thiết kế: phân trang kết quả tìm chuyến

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `page_count` | `total`: int, `size`: int | Số trang kiểu int | total = 0 trả về 0 |
| `get_page` | `trips`: list tuple, `criterion`: str, `page`: int, `size`: int | List chuỗi thông tin chuyến | Trả list chứa một chuỗi thông báo lỗi |

Các trường hợp lỗi của `get_page`:
- Size nhỏ hơn 1 hoặc lớn hơn 50: `Kích thước trang phải từ 1 đến 50`.
- Tiêu chí không có trong KEYS: `Tiêu chí không hợp lệ: <tiêu chí đã chuẩn hóa>`.
- Danh sách rỗng: `Không có chuyến`.
- Trang nhỏ hơn 1 hoặc lớn hơn tổng số trang: `Trang <page> không tồn tại (có <total_pages> trang)`.

Tiêu chí được chuẩn hóa bằng `normalize()`, nên chữ hoa và khoảng trắng thừa vẫn được chấp nhận.

## 2. Công thức số trang và vị trí

Công thức số trang:

```python
(total + size - 1) // size
```

Sử dụng phép chia nguyên, không dùng số thực.

Công thức vị trí:
- Vị trí đầu: `(page - 1) * size`.
- Vị trí cuối: `min(page * size, total)`.
- Lấy dữ liệu bằng slicing: `sorted_trips[start:end]`.

Kiểm tra công thức với size = 3:

| Số chuyến | Số trang |
|---|---|
| 0 | 0 |
| 1 | 1 |
| 3 | 1 |
| 4 | 2 |
| 7 | 3 |

Với 7 chuyến:
- Trang 1: vị trí 0 đến 3.
- Trang 2: vị trí 3 đến 6.
- Trang 3: vị trí 6 đến 7.

Số thứ tự hiển thị được tính bằng `start + index + 1`, nên trang cuối vẫn bắt đầu từ số 7.

## 3. Giải thuật get_page và lưu đồ

Các bước thực hiện:

B1. Kiểm tra size phải nằm trong khoảng từ 1 đến 50. Nếu sai, trả thông báo.

B2. Chuẩn hóa tiêu chí bằng `normalize()`.

B3. Kiểm tra tiêu chí có trong `KEYS` hay không. Nếu không, trả thông báo lỗi.

B4. Kiểm tra danh sách chuyến có rỗng hay không. Nếu rỗng, trả `Không có chuyến`.

B5. Tính tổng số trang bằng `page_count()`.

B6. Kiểm tra page có nằm trong khoảng từ 1 đến tổng số trang hay không. Nếu sai, trả thông báo.

B7. Sử dụng `sorted()` với key tương ứng trong `KEYS` để sắp xếp ổn định.

B8. Tính vị trí đầu và cuối của trang, sau đó lấy dữ liệu bằng slicing.

B9. Duyệt các chuyến trong trang và tạo chuỗi thông tin có số thứ tự toàn bảng.

Lưu đồ:

```text
          BẮT ĐẦU
              |
       Kiểm tra size
          /      \
       Sai        Đúng
        |           |
   Trả lỗi     Chuẩn hóa criterion
                    |
             Kiểm tra KEYS
               /      \
             Sai       Đúng
              |          |
           Trả lỗi   Kiểm tra list
                       /     \
                    Rỗng     Có dữ liệu
                     |          |
                  Trả lỗi   Tính số trang
                                 |
                          Kiểm tra page
                            /      \
                          Sai       Đúng
                           |          |
                        Trả lỗi   sorted với key
                                      |
                                Tính start/end
                                      |
                                  Cắt trang
                                      |
                               Tạo chuỗi kết quả
                                      |
                                   KẾT THÚC
```

## 4. Vì sao cần cách xếp ổn định

Sắp xếp ổn định giữ nguyên thứ tự ban đầu của các phần tử có cùng khóa sắp xếp.

Ví dụ ba chuyến cùng giá 250:

```python
trips = [
    ("FT101", "05:30", 250, 12),
    ("FT103", "09:15", 250, 0),
    ("FT112", "22:00", 250, 8)
]
```

Với trang có 2 chuyến, thứ tự đúng:

Trang 1:
- FT101
- FT103

Trang 2:
- FT112

Nếu thuật toán không ổn định đổi FT112 lên trước FT103 giữa hai lần gọi:
- Lần đầu trang 1 có FT101, FT103.
- Lần sau trang 2 có FT103, FT112.

FT103 xuất hiện hai lần, trong khi một chuyến khác có thể bị bỏ sót.

Dùng `sorted()` ổn định với cùng key giúp các chuyến bằng nhau luôn giữ thứ tự mở bán, tránh thay đổi vị trí giữa các lần gọi.

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `page_count(0, 3)` | 0 trang | 0 trang |
| `page_count(7, 3)` | 3 trang | 3 trang |
| `get_page([], "giờ sớm", 1, 5)` | `Không có chuyến` | `Không có chuyến` |
| `get_page([], "rẻ", 1, 5)` | `Tiêu chí không hợp lệ: rẻ` | `Tiêu chí không hợp lệ: rẻ` |
| `get_page(TRIPS, "giá tăng", 4, 3)` | `Trang 4 không tồn tại (có 3 trang)` | `Trang 4 không tồn tại (có 3 trang)` |
| `get_page(TRIPS, "giá tăng", 1, 0)` | `Kích thước trang phải từ 1 đến 50` | `Kích thước trang phải từ 1 đến 50` |
| Ba chuyến cùng giá, size = 2 | Trang 1: FT101, FT103; trang 2: FT112 | Giữ nguyên thứ tự mở bán |

Kết quả chạy thật cần được đối chiếu sau khi chạy chương trình và pytest.

## 6. Độ phức tạp

Gọi:
- n là tổng số chuyến.
- s là kích thước trang.

Một lần gọi `get_page()`:

- Chuẩn hóa và kiểm tra: O(1).
- Sắp xếp bằng `sorted()`: O(n log n).
- Cắt trang: O(s).
- Tạo chuỗi kết quả: O(s).

Tổng thời gian: O(n log n + s), thường được viết gọn là O(n log n).

Bộ nhớ phụ: O(n) do `sorted()` tạo danh sách mới.

Khi khách đọc liên tiếp p trang, mỗi lần đều sắp xếp lại toàn bộ danh sách:

O(p × (n log n + s)).

Có thể giảm chi phí bằng cách sắp xếp một lần rồi lưu danh sách đã sắp xếp trong bộ nhớ đệm (cache). Khi khách chuyển trang, chỉ cần cắt lát danh sách đã sắp xếp. Cần làm mới cache khi dữ liệu chuyến hoặc tiêu chí sắp xếp thay đổi.