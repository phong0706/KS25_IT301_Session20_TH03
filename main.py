"""Chương trình menu dòng lệnh lọc sản phẩm theo giá Nguyễn Kim."""
from loc_gia import make_catalog, money, check_price, in_range, below, at_least, suggest, add_product

def show_menu():
    print("\n===== NGUYỄN KIM - LỌC SẢN PHẨM THEO GIÁ =====")
    print("1. Xem danh mục\n2. Lọc theo giá\n3. Gợi ý theo ngân sách\n4. Thêm sản phẩm\n5. Thoát")

def show_rows(rows):
    for k, (price, code, name) in enumerate(rows, 1):
        print(f"{k}. {code} | {name} | {money(price)}")
    print(f"Có {len(rows)} sản phẩm")

def filter_menu(catalog):
    print("1. Trong khoảng giá\n2. Dưới mức giá\n3. Từ mức giá trở lên\n4. Quay lại")
    choice = input("Chọn cách lọc (1-4): ")
    if choice == '4': return
    if choice not in ('1', '2', '3'):
        print("Lỗi: Lựa chọn lọc phải từ 1 đến 4")
        return
    
    try:
        if choice == '1':
            low = check_price(input("Giá từ: "))
            high = check_price(input("Giá đến: "))
            show_rows(in_range(catalog, low, high))
        elif choice == '2':
            p = check_price(input("Giá dưới mức: "))
            show_rows(below(catalog, p))
        elif choice == '3':
            p = check_price(input("Giá từ mức: "))
            show_rows(at_least(catalog, p))
    except ValueError as e:
        print(f"Lỗi: {e}")

def main():
    catalog = make_catalog()
    codes = {item[1] for item in catalog}
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ")
        if choice == '1':
            show_rows(catalog)
        elif choice == '2':
            filter_menu(catalog)
        elif choice == '3':
            try:
                b = check_price(input("Nhập ngân sách: "))
                best, nxt = suggest(catalog, b)
                print(f"Vừa túi tiền nhất: {f'{best[1]} | {best[2]} | {money(best[0])}' if best else 'không có'}")
                print(f"Rẻ nhất vượt ngân sách: {f'{nxt[1]} | {nxt[2]} | {money(nxt[0])}' if nxt else 'không có'}")
            except ValueError as e:
                print(f"Lỗi: {e}")
        elif choice == '4':
            try:
                p = input("Giá: ")
                c = input("Mã: ")
                n = input("Tên: ")
                item, idx = add_product(catalog, codes, p, c, n)
                print(f"Đã thêm {item[1]} ở vị trí {idx + 1}")
            except ValueError as e:
                print(f"Lỗi: {e}")
        elif choice == '5':
            print(f"Danh mục có {len(catalog)} sản phẩm. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

if __name__ == "__main__":
    main()