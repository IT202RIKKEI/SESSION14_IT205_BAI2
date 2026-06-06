# Biến toàn cục lưu tổng điểm hiện tại của khách hàng
total_points = 100

# # Hàm cộng điểm thưởng
# def add_reward_points(points_earned):
#     global total_points
#     # Cố gắng lấy tổng điểm cũ cộng thêm điểm mớis
#     total_points = total_points + points_earned
#     print("Đã cộng thêm", points_earned, "điểm.")
    
#     return total_points

# # Khách mua hàng được thưởng 50 điểm
# add_reward_points(50)

# In ra kết quả
# print("Tổng điểm hiện tại của khách hàng:", total_points)

# cách 2

# Hàm cộng điểm thưởng
def add_reward_points2(total_points, points_earned):
    # Cố gắng lấy tổng điểm cũ cộng thêm điểm mớis
    print("Đã cộng thêm", points_earned, "điểm.")
    
    return total_points + points_earned

new_point = add_reward_points2(total_points, 50)

print("Tổng điểm hiện tại của khách hàng:", new_point)

# Câu 1: là biến global, vì nó được khai báo ở ngoài cùng
# Câu 2: unbound local, lỗi này do biến ở ngoài được khai báo local nhưng trong hàm lại sử dụng khai báo lại biến đó và gán lại giá trị cho nó , nên nó chỉ nhận đây là biến local và không biết giá trị để tính toán
# Câu 3: có
# câu 4: từ khóa global
# câu 5: dùng lệnh return để trả về, và tạo 1 biến mới để hứng giá trị đó