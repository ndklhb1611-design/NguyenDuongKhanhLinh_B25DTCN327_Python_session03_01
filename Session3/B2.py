mang = []
n = int(input("Nhập số phần tử: "))
for i in range(n):
    mang.append(int(input(f"Phần tử {i+1}: ")))

if len(mang) == 0:
    print("Không có số lớn nhất")
else:
    max = mang[0]
    vt = 0
    for i in range(1, len(mang)):
        if mang[i] > max:
            max = mang[i]
            vt = i
    print(f"Số lớn nhất: {max}")
    print(f"Vị trí: {vt}")
