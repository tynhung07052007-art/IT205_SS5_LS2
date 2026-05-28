# Luồng thực thi
# Chi nhánh 1:
# Biến total_students ban đầu = 0.
# Cộng lần lượt 30 + 25 + 28 = 83.
# Hiển thị đúng 83 học viên.

# Chi nhánh 2:
# Lỗi xảy ra vì biến total_students không được reset về 0 khi sang chi nhánh mới.
# Lúc bắt đầu chi nhánh 2, total_students vẫn đang là 83.
# Sau đó cộng thêm 20 + 22 + 18 = 60.
# Kết quả hiển thị = 83 + 60 = 143 (sai).

# Chi nhánh 3:
# Tương tự, biến total_students vẫn giữ giá trị 143 từ chi nhánh 2.
# Cộng thêm 35 + 32 + 30 = 97.
# Kết quả hiển thị = 143 + 97 = 240 (sai).

# Nguyên nhân
# Biến total_students được khai báo bên ngoài vòng lặp chi nhánh.
# nó cộng dồn liên tục qua các chi nhánh thay vì reset lại mỗi lần.

# Giải pháp
# Đặt biến total_students = 0 bên trong vòng lặp chi nhánh.
# mỗi chi nhánh sẽ có tổng riêng, không bị cộng dồn từ chi nhánh trước.
branch_count = int(input("Nhập số lượng chi nhánh: "))

for branch in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch}:")
    class_count = int(input("Nhập số lượng lớp của chi nhánh này: "))
    
    total_students = 0  
    
    for cls in range(1, class_count + 1):
        students = int(input(f"Nhập số học viên của lớp {cls}: "))
        total_students += students
    
    print(f"Chi nhánh {branch}: {total_students} học viên")
