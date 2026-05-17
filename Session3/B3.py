n = int(input("Nhập số phần tử n: "))

if n < 0:
    print("Số lượng phần tử không hợp lệ")
elif n == 0:
    print("Mảng không có phần tử")
else:
    mang = []
    for i in range(n):
        mang.append(float(input(f"Phần tử {i+1}: ")))

    dem = 0
    for x in mang:
        if x < 0 and x == int(x):
            dem += 1

    print(dem)
