import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5",
    "P04-Sạc Dự Phòng-300000",
    "P05-Cáp Sạc Nhanh-150000VND-4.9"
]


def display_labels():
    """
    Chức năng 1: Hiển thị tem nhãn sản phẩm.
    Sử dụng split, format_map và F-String.
    """
    print("\n--- DANH SÁCH TEM NHÃN ---")

    for product in product_list:
        parts = product.split('-')

        try:
            code = parts[0]
            name = parts[1]
            price_str = parts[2]
            rating_str = parts[3]

            if not price_str.isdigit():
                raise ValueError

            float(rating_str)

            product_info = {
                "code": f"{code:<10}",
                "name": f"{name:<25}",
                "price": f"{int(price_str):,}",
                "rating": rating_str
            }

            template = (
                "Mã: {code} | "
                "Tên: {name} | "
                "Giá: {price} VND | "
                "Rating: {rating}*"
            )

            print(template.format_map(product_info))

        except IndexError:
            print(
                f"-> Bỏ qua sản phẩm [{parts[0]}] "
                f"do sai cấu trúc dữ liệu (thiếu trường thông tin)."
            )

        except ValueError:
            print(
                f"-> Bỏ qua sản phẩm [{parts[0]}] "
                f"do lỗi định dạng dữ liệu."
            )


def sort_products():
    """
    Chức năng 2: Sắp xếp thông minh bằng sort() và lambda.
    Ưu tiên Rating cao xuống thấp, tiếp theo là Giá thấp đến cao.
    """
    global product_list

    print("\n--- SẮP XẾP SẢN PHẨM ---")

    valid_products = []

    for product in product_list:
        parts = product.split('-')

        try:
            if len(parts) != 4:
                raise ValueError

            int(parts[2])
            float(parts[3])

            valid_products.append(product)

        except ValueError:
            continue

    valid_products.sort(
        key=lambda product: (
            -float(product.split('-')[3]),
            int(product.split('-')[2])
        )
    )

    product_list = valid_products

    print("Đã sắp xếp thành công! Cập nhật danh sách hợp lệ:")

    for index, product in enumerate(product_list, 1):
        print(f"{index}. {product}")


def calculate_inventory():
    """
    Chức năng 3: Tính tổng giá trị kho hàng bằng reduce().
    """
    print("\n--- TỔNG GIÁ TRỊ KHO ---")

    prices = []

    for product in product_list:
        parts = product.split('-')

        try:
            if len(parts) != 4:
                raise ValueError

            prices.append(int(parts[2]))

        except ValueError:
            continue

    if not prices:
        print("Không có mặt hàng nào hợp lệ để tính toán.")
        return 0

    total_value = functools.reduce(
        lambda acc, current: acc + current,
        prices
    )

    print(
        f"Tổng giá trị các mặt hàng hiện tại là: "
        f"{total_value:,} VND."
    )

    return total_value


def start_system():
    """
    Điều hướng menu chính.
    """
    while True:
        print("\n============= E-COMMERCE ANALYTICS =============")
        print("1. Hiển thị tem nhãn sản phẩm (format_map & F-String)")
        print("2. Sắp xếp sản phẩm thông minh (sort key)")
        print("3. Tính tổng giá trị kho hàng (reduce)")
        print("4. Đóng hệ thống")
        print("================================================")

        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":
            display_labels()

        elif choice == "2":
            sort_products()

        elif choice == "3":
            calculate_inventory()

        elif choice == "4":
            print("Hệ thống đã đóng. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng thử lại.")


start_system()