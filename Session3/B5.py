n = int(input("Nhập số phần tử n: "))

if n < 0:
    print("Số lượng phần tử không được âm")
elif n == 0:
    print("Mảng không có phần tử")
else:
    mang = []
    for i in range(n):
        mang.append(input(f"Phần tử {i+1}: "))

    tong = 0
    dem = 0
    for x in mang:
        try:
            tong += float(x)
            dem += 1
        except:
            pass

    if dem == 0:
        print("Không có phần tử nào là số")
    else:
        if tong == int(tong):
            print(int(tong))
        else:
            print(tong)
