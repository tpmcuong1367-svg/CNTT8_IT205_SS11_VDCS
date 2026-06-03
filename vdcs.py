product_list = [
    {"product_id": "SP001", "product_name": "Áo polo nam", "price": 299000, "quantity": 20},
    {"product_id": "SP002", "product_name": "Quần kaki nam", "price": 399000, "quantity": 15},
    {"product_id": "SP003", "product_name": "Váy công sở nữ", "price": 459000, "quantity": 10}
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====\n1. Hiển thị danh sách sản phẩm\n2. Thêm sản phẩm mới\n3. Cập nhật thông tin sản phẩm\n4. Xóa sản phẩm theo mã\n5. Thoát chương trình\n==========================================")
    choice = input("Nhập lựa chọn của bạn (1-5): ")

    if choice not in ["1", "2", "3", "4", "5"]:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    if choice == "1":
        if not product_list:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for i, p in enumerate(product_list, 1):
                print(f"{i}. Mã SP: {p['product_id']} | Tên: {p['product_name']} | Giá: {p['price']} | Số lượng: {p['quantity']}")

    elif choice == "2":
        pid = input("Nhập mã sản phẩm: ").strip().upper()
        if any(p["product_id"] == pid for p in product_list):
            print("Mã sản phẩm bị trùng")
            continue
            
        name = input("Nhập tên sản phẩm: ")
        pri, qty = input("Nhập giá sản phẩm: "), input("Nhập số lượng sản phẩm: ")
        
        if not (pri.isdigit() and qty.isdigit()) or pri == "0" or qty == "0":
            print("Giá/Số lượng không hợp lệ")
            continue

        product_list.append({"product_id": pid, "product_name": name, "price": int(pri), "quantity": int(qty)})
        print("Thêm sản phẩm thành công")

    elif choice == "3":
        pid = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
        p = next((item for item in product_list if item["product_id"] == pid), None)
        
        if not p:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")
            continue

        name = input("Nhập tên sản phẩm mới: ")
        pri, qty = input("Nhập giá sản phẩm mới: "), input("Nhập số lượng tồn kho mới: ")

        if not (pri.isdigit() and qty.isdigit()) or pri == "0" or qty == "0":
            print("Giá/Số lượng không hợp lệ")
            continue

        p.update({"product_name": name, "price": int(pri), "quantity": int(qty)})
        print("Cập nhật sản phẩm thành công")

    elif choice == "4":
        pid = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
        p = next((item for item in product_list if item["product_id"] == pid), None)
        
        if p:
            product_list.remove(p)
            print("Xóa sản phẩm thành công")
        else:
            print("Không tìm thấy mã sản phẩm cần xoá!")

    elif choice == "5":
        print("Thoát chương trình.")
        break