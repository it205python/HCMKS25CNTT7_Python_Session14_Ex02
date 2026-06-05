""" (1) Phân tích lỗi Hãy trả lời các câu hỏi sau
Biến total_points được khai báo ở dòng 2 là biến toàn cục (Global) hay cục bộ (Local)? -> đang là biến toàn cục
Tại sao? -> nó nằm bên ngoài hàm
Hãy giải thích thông báo lỗi: UnboundLocalError: local variable 'total_points' referenced before assignment. 
Tại sao Python lại coi total_points bên trong hàm là biến cục bộ (local variable) dù bên ngoài đã khai báo rồi? 
-> total_points đang làm phép gán, python mặc định xem là biến cục bộ của hàm
Nếu chúng ta chỉ muốn đọc (print) biến total_points bên trong hàm thay vì thay đổi (gán) nó thì chương trình có bị lỗi không? -> không bị lỗi
Cách sửa 1: Từ khóa (keyword) nào trong Python giúp chúng ta khai báo bên trong hàm rằng: 
"Hãy sử dụng và thay đổi biến toàn cục ở bên ngoài, đừng tạo biến cục bộ mới"? Viết lại dòng lệnh đó. -> global total_points
Cách sửa 2 (Clean code hơn - Ưu tiên): Thay vì can thiệp trực tiếp vào biến toàn cục, một hàm tốt (pure function) 
nên nhận tham số đầu vào (tổng điểm cũ, điểm mới) và dùng lệnh gì để trả về tổng điểm đã cộng? -> return"""

# (2) Sửa lỗi Viết lại source code đúng chuẩn. Hãy sửa lại theo Cách 2 (sử dụng tham số và trả về giá trị thay vì dùng biến toàn cục bên trong hàm) để code rõ ràng và ít lỗi ngầm hơn. Đảm bảo hệ thống hoạt động chính xác:
# Không còn lỗi UnboundLocalError.
# Console in ra: Đã cộng thêm 50 điểm. Tổng điểm hiện tại của khách hàng: 150
# Biến toàn cục lưu tổng điểm hiện tại của khách hàng
total_points = 100

# Hàm cộng điểm thưởng
def add_reward_points(total_points, points_earned):
    # Cố gắng lấy tổng điểm cũ cộng thêm điểm mới
    total_points = total_points + points_earned
    print("Đã cộng thêm", points_earned, "điểm.")
    return total_points

# Khách mua hàng được thưởng 50 điểm
# add_reward_points(total_points, 50)
result = add_reward_points(total_points, 50)
# In ra kết quả
print("Tổng điểm hiện tại của khách hàng:", result)