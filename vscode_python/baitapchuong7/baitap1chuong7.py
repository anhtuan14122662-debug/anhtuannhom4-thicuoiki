fname = input("Enter a file name: ")
try:
    fhand = open(fname)
except:
    print("File cannot be opened:", fname)
    quit()

count = 0
for line in fhand:
    line = line.rstrip()
    print(line.upper())
    count = count + 1
    if count >= 5:
        break