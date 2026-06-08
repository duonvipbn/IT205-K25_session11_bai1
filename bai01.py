'''
Phân tích
Số phần tử ban đầu: 4 phần tử.

Vị trí "SP001": Index 0. Dòng product_info[1] sai vì index 1 là Tên sản phẩm.

Vị trí "Áo polo nam": Index 1. Dòng product_info[2] sai vì index 2 là Kích cỡ.

Lỗi product_info.length(): Tuple không có phương thức .length(). Muốn đếm phần tử phải dùng hàm toàn cục len(product_info).

Lỗi product_info[3] = 279000: Không hợp lệ vì Tuple là dữ liệu bất biến (immutable), không cho phép sửa trực tiếp.

Cách cập nhật giá: Phải tạo một Tuple mới chứa giá trị mới.


'''
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

product_code = product_info[0]
product_name = product_info[1]
product_length = len(product_info)

product_info = (product_info[0], product_info[1], product_info[2], 279000)

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)