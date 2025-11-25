# 1. Nhập tên file và mở file
fname = input("Enter file: ")
try:
    fhand = open(fname)
except:
    print("File not found:", fname)
    quit()

# 2. Tạo một danh sách rỗng để chứa các từ duy nhất
ket_qua = list() 

# 3. Duyệt qua từng dòng trong file
for line in fhand:
    # Tách dòng thành các từ nhỏ (mặc định split theo dấu cách)
    words = line.split()
    
    # 4. Duyệt qua từng từ trong danh sách từ vừa tách
    for word in words:
        # Kiểm tra: Nếu từ này CHƯA có trong danh sách kết quả
        if word not in ket_qua:
            # Thì thêm nó vào
            ket_qua.append(word)

# 5. Sắp xếp danh sách theo thứ tự A-Z
ket_qua.sort()

# 6. In kết quả ra màn hình
print(ket_qua)