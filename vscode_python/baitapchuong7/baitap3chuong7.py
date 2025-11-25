fname = input("Enter the file name: ")

# 1. Kiểm tra Easter Egg trước tiên
if fname == "na na boo boo":
    print("NA NA BOO BOO TO YOU - You have been punk'd!")
    quit() # Dừng chương trình ngay tại đây, không làm gì thêm

# 2. Nếu không phải Easter Egg thì mở file bình thường
try:
    fhand = open(fname)
except:
    print("File cannot be opened:", fname)
    quit()

count = 0
for line in fhand:
    # 3. Đếm số dòng bắt đầu bằng 'Subject:' theo yêu cầu đề bài
    if line.startswith('Subject:'):
        count = count + 1

print("There were", count, "subject lines in", fname)