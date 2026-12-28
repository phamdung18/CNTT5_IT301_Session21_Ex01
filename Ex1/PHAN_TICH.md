# Phân tích và sửa lỗi `don_cua_khach.py`

## 1. Truy vết `insert_position(keys, "KH03")` của mã hiện tại

Với `keys = [KH01, KH03, KH03, KH03, KH05, KH07, KH07]`, mã cũ dừng ngay khi gặp phần tử bằng `target`:

| Vòng | `lo` | `hi` | `mid` | `keys[mid]` | `ket_qua` | Quyết định |
|---|---:|---:|---:|---|---:|---|
| 1 | 0 | 6 | 3 | KH03 | 7 | Bằng `target` nên `return 3` ngay |

Kết quả mã cũ là `3`; kết quả đúng phải là `1`, tức vị trí đầu tiên có mã khách `>= KH03`.

## 2. Nguyên nhân thiếu đơn của `KH03`

Dòng `if keys[mid] == target: return mid` làm thuật toán trả về vị trí 3, là phần tử cuối cùng trong nhóm `KH03`. `orders_of` bắt đầu từ đó nên chỉ lấy `GH10088` rồi gặp `KH05` và dừng.

Dòng này trái với bước B3 của giải thuật vị trí chèn: khi `keys[mid] >= target` phải ghi `ket_qua = mid` rồi tiếp tục tìm sang trái bằng `hi = mid - 1`, không được dừng khi bằng nhau.

`KH01` vẫn đúng vì nhóm chỉ có một đơn và vị trí tìm được là 0; không có các phần tử `KH01` đứng trước để bị bỏ sót.

## 3. Truy vết `orders_of(orders, "KH07")` của mã hiện tại

Hàm tìm vị trí trả về `i = 5`. Các vòng lặp là:

| Vòng | `i` | `keys[i]` | Hành động |
|---|---:|---|---|
| 1 | 5 | KH07 | Thêm `GH10160`, tăng `i` lên 6 |
| 2 | 6 | KH07 | Thêm `GH10194`, tăng `i` lên 7 |
| 3 | 7 | Không đọc được | Đọc `keys[7]` gây `IndexError` |

Lỗi xảy ra khi kiểm tra `while keys[i] == customer` ở vòng 3.

Điều kiện đúng là:

```python
while i < len(keys) and keys[i] == customer:
```

Hai vế phải theo đúng thứ tự này vì Python đánh giá từ trái sang phải và có short-circuit. Khi `i == len(keys)`, vế `i < len(keys)` là `False`, nên Python không đọc `keys[i]`. Nếu đặt `keys[i] == customer` trước, vẫn đọc chỉ số ngoài phạm vi và lỗi. Vì vậy lỗi chỉ lộ ra với khách có đơn ở cuối list: sau đơn cuối, chỉ số tăng đúng bằng `len(keys)`; khách ở giữa gặp mã khách khác trước khi vượt cuối.

## 4. Truy vết `insert_position` sau khi sửa

Vẫn với `keys = [KH01, KH03, KH03, KH03, KH05, KH07, KH07]`:

| Vòng | `lo` | `hi` | `mid` | `keys[mid]` | `ket_qua` sau vòng | Quyết định |
|---|---:|---:|---:|---|---:|---|
| 1 | 0 | 6 | 3 | KH03 | 3 | Bằng, ghi kết quả và tìm tiếp bên trái (`hi = 2`) |
| 2 | 0 | 2 | 1 | KH03 | 1 | Bằng, ghi kết quả và tìm tiếp bên trái (`hi = 0`) |
| 3 | 0 | 0 | 0 | KH01 | 1 | Nhỏ hơn, tìm sang phải (`lo = 1`) |

Sau đó `lo = 1 > hi = 0`, trả `ket_qua = 1`, là vị trí đầu tiên của `KH03`.

## 5. Độ phức tạp

Tạo list `keys` từ `orders` mất `O(n)`. Bản thân tìm nhị phân mất `O(log n)` và quét các đơn của khách mất `O(k)`, nên toàn bộ hàm hiện tại là `O(n + log n + k)`, thường viết gọn là `O(n + k)` do phải tạo `keys`. Nếu `keys` đã có sẵn thì phần tìm và lấy kết quả là `O(log n + k)`, so với duyệt cả list là `O(n)`.

Để đếm số đơn mà không quét từng đơn, dùng hai lần tìm nhị phân:

```text
trai = lower_bound(customer)
phai = upper_bound(customer)
so_don = phai - trai
```

Với mã khách hai chữ số, `upper_bound(customer)` có thể thực hiện bằng `insert_position(keys, mã_khách_kế_tiếp)`. Ví dụ `KH03` dùng `insert_position(keys, "KH04")`; với `KH99` cần một giá trị lớn hơn mọi mã hợp lệ, chẳng hạn `"KI00"`. Khi đó cả hai lần đều là `O(log n)` sau khi có `keys`.

## 6. Bộ dữ liệu thử và kết quả

Các kết quả dưới đây là kết quả thực tế khi chạy các trường hợp biên với mã đã sửa.

| Bộ | `orders` | Khách | Kết quả mong đợi | Kết quả thật |
|---|---|---|---|---|
| 1. List rỗng | `[]` | `KH03` | `[]` | `[]` |
| 2. Nhỏ hơn mọi mã | `[(KH03, GH3), (KH05, GH5)]` | `KH01` | `[]` | `[]` |
| 3. Lớn hơn mọi mã | `[(KH01, GH1), (KH03, GH3)]` | `KH99` | `[]` | `[]` |
| 4. Nhiều đơn ở giữa | `[(KH01, GH1), (KH03, GH3a), (KH03, GH3b), (KH05, GH5)]` | `KH03` | `[GH3a, GH3b]` | `[GH3a, GH3b]` |
| 5. Nhiều đơn ở cuối | `[(KH01, GH1), (KH07, GH7a), (KH07, GH7b)]` | `KH07` | `[GH7a, GH7b]` | `[GH7a, GH7b]` |

## 7. Kết quả sửa mã

Đã sửa `insert_position` để không dừng khi gặp mã bằng nhau, đồng thời sửa vòng lặp trong `orders_of` để kiểm tra giới hạn chỉ số trước khi đọc phần tử.

Chạy `python don_cua_khach.py` cho kết quả:

```text
KH03 -> ['GH10047', 'GH10052', 'GH10088']
KH01 -> ['GH10021']
KH04 -> []
KH07 -> ['GH10160', 'GH10194']
```
