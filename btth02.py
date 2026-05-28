# PHÂN TÍCH & THIẾT KẾ GIẢI PHÁP
# INPUT:
# Tên shop
# Tên sản phẩm
# Mô tả sản phẩm
# Danh mục
# Từ khóa tìm kiếm
# Mã giảm giá

# OUTPUT:
# Dữ liệu sau chuẩn hóa
# Thống kê mô tả
# Kiểm tra mã giảm giá
# Thay thế từ khóa

# THIẾT KẾ GIẢI PHÁP:
# Dùng while tạo menu
# Dùng match-case xử lý chức năng
# Dùng các hàm string:
#   strip(), lower(), upper(),
#   title(), split(), replace(), count()

# THUẬT TOÁN:
# 1. Hiển thị menu
# 2. Nhập lựa chọn
# 3. Kiểm tra dữ liệu hợp lệ
# 4. Thực hiện chức năng tương ứng
# 5. In kết quả
# 6. Lặp lại cho đến khi chọn thoát


product_description = ""

discount_codes = []

while True:
    print("""========== HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPPEE ==========
    1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê
    2. Chuẩn hóa tên shop
    3. Kiểm tra mã giảm giá hợp lệ
    4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm
    5. Thoát chương trình
    """)
    choice = input("Nhập lựa chọn: ")

    if choice.isdigit() == False:
        print("Lựa chọn không hợp lệ")
        continue
    choice = int(choice)
    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ")
        continue
    match choice:

        case 1:
            shop_name = input("Nhập tên shop: ")
            shop_name = shop_name.strip()
            if shop_name == "":
                print("Tên shop không được bỏ trống")
                continue
            product_name = input("Nhập tên sản phẩm: ")
            product_name = product_name.strip()
            product_name = product_name.title()
            product_description = input("Nhập mô tả sản phẩm: ")
            product_description = product_description.strip()
            if product_description == "":
                print("Mô tả sản phẩm không được rỗng")
                continue
            category = input("Nhập danh mục sản phẩm: ")
            category = category.strip()
            category = category.lower()
            keywords_input = input("Nhập từ khóa: ")
            keyword_list = keywords_input.split(",")
            i = 0
            while i < len(keyword_list):
                keyword_list[i] = keyword_list[i].strip()
                i = i + 1
            description_length = len(product_description)
            keyword_count = len(keyword_list)
            print("===== THỐNG KÊ =====")
            print("Tên shop:", shop_name)
            print("Tên sản phẩm:", product_name)
            print("Mô tả:", product_description)
            print("Độ dài mô tả:", description_length)
            print("Danh mục:", category)
            print("Danh sách từ khóa:", keyword_list)
            print("Số lượng từ khóa:", keyword_count)
            print("Mô tả chữ thường:")
            print(product_description.lower())
            print("Mô tả chữ hoa:")
            print(product_description.upper())

        case 2:
            shop_name = input("Nhập tên shop: ")
            print("Tên shop ban đầu:", shop_name)
            shop_name = shop_name.strip()
            shop_name = shop_name.lower()
            shop_name = shop_name.replace(" ", "-")
            if shop_name.startswith("shop-") == False:
                shop_name = "shop-" + shop_name
            print("Tên shop sau chuẩn hóa:", shop_name)

        case 3:
            discount_code = input("Nhập mã giảm giá: ")
            discount_code = discount_code.strip()
            if discount_code == "":
                print("Mã giảm giá không được rỗng")
            elif " " in discount_code:
                print("Mã giảm giá không được chứa khoảng trắng")
            elif len(discount_code) < 6 or len(discount_code) > 12:
                print("Mã giảm giá phải từ 6 đến 12 ký tự")
            elif discount_code.isupper() == False:
                print("Mã giảm giá phải viết hoa toàn bộ")
            elif discount_code.isalnum() == False:
                print("Mã giảm giá chỉ chứa chữ và số")
            elif discount_code.startswith("SALE") == False:
                print("Mã giảm giá phải bắt đầu bằng SALE")
            else:
                print("Mã giảm giá hợp lệ")
                discount_codes.append(discount_code)
                print("Danh sách mã giảm giá:")
                print(discount_codes)

        case 4:
            if product_description == "":
                print("Chưa có mô tả sản phẩm")
                continue
            old_keyword = input("Nhập từ khóa cần tìm: ")
            new_keyword = input("Nhập từ khóa thay thế: ")
            if old_keyword in product_description:
                count = product_description.count(old_keyword)
                updated_description = product_description.replace(old_keyword, new_keyword)
                print("Số lần xuất hiện:", count)
                print("Mô tả sau thay thế:")
                print(updated_description)
            else:
                print("Không tìm thấy từ khóa")

        case 5:
            print("Thoát chương trình")
            break