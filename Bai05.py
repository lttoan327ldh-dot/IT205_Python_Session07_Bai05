# =====================================================
# HỆ THỐNG QUẢN LÝ & GIẢI MÃ DỮ LIỆU KHO HÀNG
# =====================================================
#
# PHÂN TÍCH INPUT / OUTPUT
#
# Input:
# - Lựa chọn menu (1-4)
# - Đuôi serial cần tra cứu (chuỗi)
# - Dữ liệu lô hàng raw_batch (chuỗi)
#
# Output:
# - Hiển thị dữ liệu gốc
# - Báo cáo kiểm kê đã chuẩn hóa
# - Kết quả tra cứu sản phẩm
# - Thông báo lỗi hoặc thoát chương trình
#
# GIẢI PHÁP
#
# 1. Tách sản phẩm bằng dấu ';'
# 2. Chuẩn hóa:
#    - strip()
#    - upper()
# 3. Tách mã sản phẩm bằng dấu '-'
# 4. Chuyển năm:
#    23 -> 2023
#    24 -> 2024
# 5. Kiểm tra serial:
#    - isdigit() -> Pass
#    - Ngược lại -> Lỗi Serial - Reject
# 6. Đếm số sản phẩm hợp lệ
# 7. Tra cứu theo 2 ký tự cuối của serial
#
# PSEUDOCODE
#
# while True:
#     Hiển thị menu
#     Nhập lựa chọn
#
#     Nếu 1:
#         In dữ liệu gốc
#
#     Nếu 2:
#         Giải mã và in báo cáo
#
#     Nếu 3:
#         Nhập đuôi serial
#         Tìm kiếm
#
#     Nếu 4:
#         Thoát chương trình
#
#     Ngược lại:
#         Báo lỗi
# =====================================================

raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 "


def decode_products():
    products = []
    valid_count = 0

    items = raw_batch.split(";")

    for item in items:
        product_code = item.strip().upper()

        parts = product_code.split("-")

        if len(parts) != 4:
            continue

        product_type = parts[0]
        country = parts[1]
        year = "20" + parts[2]
        serial = parts[3]

        if serial.isdigit():
            status = "Pass"
            valid_count += 1
        else:
            status = "Lỗi Serial - Reject"

        products.append({
            "product_type": product_type,
            "country": country,
            "year": year,
            "serial": serial,
            "status": status
        })

    return products, valid_count


while True:
    print("\n===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====")
    print("1. Hiển thị chuỗi mã vạch gốc")
    print("2. Giải mã, làm sạch và in báo cáo kiểm kê")
    print("3. Tra cứu nhanh theo đuôi Serial")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()

    if choice == "1":
        print("\nDỮ LIỆU GỐC:")
        print(raw_batch)

    elif choice == "2":
        products, valid_count = decode_products()

        print("\n===== BÁO CÁO KIỂM KÊ =====")
        print(
            f"{'MÃ SP':<10} "
            f"{'XUẤT XỨ':<10} "
            f"{'NĂM SX':<10} "
            f"{'SERIAL':<10} "
            f"{'TRẠNG THÁI':<25}"
        )
        print("-" * 70)

        for product in products:
            print(
                f"{product['product_type']:<10} "
                f"{product['country']:<10} "
                f"{product['year']:<10} "
                f"{product['serial']:<10} "
                f"{product['status']:<25}"
            )

        print(
            f"\nĐã giải mã thành công {valid_count} sản phẩm hợp lệ / "
            f"Tổng số {len(products)} sản phẩm."
        )

    elif choice == "3":
        serial_suffix = input(
            "Nhập 2 số cuối của Serial cần tìm: "
        ).strip()

        products, _ = decode_products()

        found = False

        for product in products:
            if product["serial"][-2:] == serial_suffix:
                print("\n===== KẾT QUẢ TRA CỨU =====")
                print(f"Mã SP: {product['product_type']}")
                print(f"Xuất xứ: {product['country']}")
                print(f"Năm SX: {product['year']}")
                print(f"Serial: {product['serial']}")
                print(f"Trạng thái: {product['status']}")
                found = True

        if not found:
            print("Không tìm thấy sản phẩm phù hợp")

    elif choice == "4":
        print("Đóng ca kiểm kho. Chào tạm biệt!")
        break

    else:
        print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")