# 1. Tạo một danh sách rỗng
ds_so = list()

while True:
    # 2. Nhập dữ liệu từ bàn phím
    inp = input('Enter a number: ')
    
    # 3. Kiểm tra điều kiện dừng
    if inp == 'done':
        break
        
    # 4. Kiểm tra xem có phải số hợp lệ không
    try:
        fval = float(inp)
    except:
        print('Invalid input')
        continue
    
    # 5. Quan trọng: Thêm số vừa nhập vào danh sách
    ds_so.append(fval)

# 6. Tính toán và in kết quả sau khi vòng lặp kết thúc
# Kiểm tra nếu danh sách có dữ liệu thì mới tính
if len(ds_so) > 0:
    print('Maximum:', max(ds_so))
    print('Minimum:', min(ds_so))
else:
    print("Bạn chưa nhập số nào cả!")
    