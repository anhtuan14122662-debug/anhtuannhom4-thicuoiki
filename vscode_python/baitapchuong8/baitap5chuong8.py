fname = input("Enter a file name: ")

try:
    fhand = open(fname)
except:
    print("File cannot be opened:", fname)
    quit()

count = 0

for line in fhand:
    # 1. Loại bỏ xuống dòng thừa
    line = line.rstrip()
    
    # 2. Chỉ xử lý dòng bắt đầu bằng "From " (Lưu ý có dấu cách phía sau)
    # Nếu dòng KHÔNG bắt đầu bằng "From ", ta bỏ qua
    if not line.startswith('From '):
        continue
        
    # 3. Tách dòng thành các từ
    words = line.split()
    
    # 4. Lấy từ thứ 2 (vị trí index là 1) -> Đây là email
    email = words[1]
    
    # 5. In email ra
    print(email)
    
    # 6. Tăng biến đếm
    count = count + 1

# 7. In tổng số dòng tìm được
print("There were", count, "lines in the file with From as the first word")