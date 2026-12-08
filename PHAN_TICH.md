# Phân tích và thiết kế: đặt cọc CellphoneS

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Menu chính | lựa chọn (str) | thực hiện 1-5 | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| 1.1 Xem toàn bộ | cách xem (str) | `to_text()`, `Tổng: <n> khách` | Menu phụ sai: `Lựa chọn không hợp lệ.` |
| 1.2 Xem trang | vị trí (int, 1..n) | tối đa 3 dòng `<vị trí>. <mã>`; trang cuối có thể ít hơn | `Lỗi: Vị trí phải là số nguyên`, `Lỗi: Vị trí phải từ 1 đến <n>` |
| 2. Đặt cọc | mã (str) | `Đã nhận cọc của <mã>, vị trí <p>.` | `Lỗi: Mã khách phải có dạng KH và 3 chữ số`, `Lỗi: Khách <mã> đã có trong danh sách` |
| 3. Chèn ưu tiên | mã (str), vị trí (int, 1..n+1) | `Đã chèn <mã> vào vị trí <p>.` | Kiểm tra mã trước (như chức năng 2), vị trí sau: `Lỗi: Vị trí phải từ 1 đến <n+1>` hoặc `phải là số nguyên` |
| 4. Hủy suất | vị trí (int, 1..n) | `Đã hủy suất của <mã> (vị trí <p>).` | `Lỗi: Danh sách đặt cọc đang trống`, lỗi vị trí như 1.2 |
| 5. Thoát | không | `Đã lưu danh sách đặt cọc. Tạm biệt!` | không |

Chương trình mẫu giữ danh sách trong bộ nhớ, không ghi ra tệp.

## 2. Luồng chương trình

```
customers = make_list()
lặp:
    in menu, đọc lựa chọn
    1: đọc cách xem; 1 -> in toàn bộ; 2 -> đọc vị trí, page(); khác -> báo sai
    2: đọc mã; deposit()
    3: đọc mã, vị trí; prioritize()
    4: nếu không rỗng thì đọc vị trí; cancel_at()
    5: chào, thoát
    khác: báo lựa chọn không hợp lệ
    nếu ValueError: in "Lỗi: <thông báo>"
```

## 3. Sơ đồ con trỏ khi chèn, hủy

```
Chèn X vào vị trí 1
trước: head -> A -> B -> C -> None            tail = C
       X.next = head (A); head = X
sau:   head -> X -> A -> B -> C -> None       tail = C
(danh sách rỗng: head = tail = X)

Chèn X vào giữa (vị trí 3)
trước: head -> A -> B -> C -> None            previous = B
       X.next = B.next (C); B.next = X
sau:   head -> A -> B -> X -> C -> None       head, tail không đổi

Chèn X vào vị trí n + 1
trước: head -> A -> B -> C -> None            previous = C = tail
       X.next = None; C.next = X; tail = X
sau:   head -> A -> B -> C -> X -> None       tail = X

Hủy vị trí n
trước: head -> A -> B -> C -> None            previous = B, target = C
       B.next = C.next (None); tail = B
sau:   head -> A -> B -> None                 tail = B
(n = 1: head = tail = None)
```

## 4. Số node đi qua và Big-O

n là số khách, k là vị trí đếm từ 1.

| Phương thức | Số node đi qua (vị trí k) | Big-O |
|---|---|---|
| get | k | O(k), xấu nhất O(n) |
| insert_at | k = 1: 0; k >= 2: k - 1 (đến node đứng trước) | k = 1: O(1); xấu nhất O(n) |
| remove_at | k = 1: chỉ head; k >= 2: k - 1 node phía trước và node bị xóa | k = 1: O(1); xấu nhất O(n) |
| page | k - 1 node bỏ qua, đọc tối đa 3 node | O(n) vì gọi count() để kiểm tra vị trí |
| add_last | 0 (dùng tail) | O(1) |
| count | n | O(n) |

Chèn vị trí n + 1 bằng insert_at vẫn đi n node; add_last thì O(1).
Các hàm nghiệp vụ (deposit, prioritize, cancel_at) vẫn là O(n) vì còn kiểm tra trùng mã hoặc gọi count().

## 5. So với list Python

Chèn ở vị trí 1:

- list Python: `insert(0, x)` phải dời cả n phần tử sang phải một ô, O(n).
- Danh sách liên kết: tạo node, gán `next` và `head`, không dời phần tử nào, O(1).

Đổi lại, list truy cập theo chỉ số O(1), danh sách liên kết phải đi từ head, O(n).