# Phân tích và thiết kế: lọc sản phẩm theo giá Nguyễn Kim

## 1. Input / Output
- **Lọc giá**: Nhập số nguyên (có thể có dấu chấm). Output là danh sách sản phẩm thỏa mãn hoặc thông báo lỗi nếu khoảng ngược.
- **Gợi ý**: Nhập ngân sách. Output là 2 sản phẩm (vừa túi tiền nhất, rẻ nhất vượt ngân sách) hoặc "không có".
- **Thêm sản phẩm**: Nhập giá, mã, tên. Output là vị trí chèn hoặc thông báo lỗi định dạng/trùng mã.

## 2. Luồng chương trình
1. Khởi tạo danh mục (list các tuple).
2. Vòng lặp `while True` hiển thị menu chính.
3. Dùng `try-except` để bắt `ValueError` từ các hàm nghiệp vụ và in ra `Lỗi: <message>`.

## 3. Mốc tìm cho bisect
- `bisect_left(catalog, (giá, ""))`: Vì tuple so sánh theo phần tử đầu (giá), nếu giá bằng nhau, nó sẽ so sánh mã. Mã sản phẩm bắt đầu bằng "NK", nên `""` luôn nhỏ hơn mọi mã, đảm bảo con trỏ nằm ở đầu nhóm sản phẩm cùng giá.
- Bảng vị trí:
  - 3.990.000: `bisect_left` trả về index 1 (trước NK1002).
  - 4.000.000: `bisect_left` trả về index 3 (sau NK1005).

## 4. Mốc "giá đến + 1"
- Thay vì dùng `giá đến + 1` (có thể gây lỗi nếu giá là số nguyên lớn), ta dùng `bisect_right(catalog, (giá đến, "ZZZZ"))`.
- `bisect_right` tìm vị trí sau phần tử cuối cùng thỏa mãn điều kiện. Với mã "ZZZZ" (lớn hơn mọi mã NKxxxx), ta đảm bảo bao gồm tất cả sản phẩm có giá bằng `giá đến`.

## 5. Big-O
- **Truy vấn**: `O(log N)` do sử dụng `bisect`.
- **Thêm sản phẩm**: `O(N)` do `insort` phải dịch chuyển các phần tử trong list.

## 6. Lưu đồ (ASCII)
```
[Bắt đầu] -> [Menu] -> [Chọn chức năng]
    |           |
    |----<1>----[Xem danh mục]
    |----<2>----[Lọc giá (bisect)]
    |----<3>----[Gợi ý (bisect)]
    |----<4>----[Thêm (insort)]
    |----<5>----[Thoát]
```