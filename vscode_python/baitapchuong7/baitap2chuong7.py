# 1. Nhập tên file
ten_file = input("Enter the file name: ")

try:
    fhand = open(ten_file)
except:
    print("File cannot be opened:", ten_file)
    quit()

# 2. Khởi tạo các biến để tính toán
count = 0   # Biến đếm số dòng tìm thấy
total = 0.0 # Biến tổng giá trị

# 3. Duyệt qua từng dòng trong file
for line in fhand:
    # Nếu dòng KHÔNG bắt đầu bằng cụm từ này thì bỏ qua, đi tới dòng tiếp theo
    if not line.startswith("X-DSPAM-Confidence:"):
        continue
    
    # 4. Xử lý dòng tìm được
    # Tìm vị trí dấu hai chấm ":"
    vitri_dau_hai_cham = line.find(':')
    
    # Cắt chuỗi từ sau dấu hai chấm đến hết dòng
    # (cộng 1 để bỏ qua chính cái dấu hai chấm đó)
    chuoi_so = line[vitri_dau_hai_cham + 1:]
    
    # Chuyển chuỗi vừa cắt thành số thực (float)
    so_thuc = float(chuoi_so)
    
    # 5. Cộng dồn vào tổng và tăng biến đếm
    count = count + 1
    total = total + so_thuc

# 6. Tính trung bình và in kết quả
if count > 0:
    average = total / count
    print("Average spam confidence:", average)
else:
    print("Không tìm thấy dòng nào phù hợp trong file.")