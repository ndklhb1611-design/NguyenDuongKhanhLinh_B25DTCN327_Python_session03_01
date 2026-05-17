n = int(input("Nhập số phần tử n: "))

if n < 0:
    print("Số lượng phần tử không được nhỏ hơn 0")
elif n == 0:
    print("Mảng không có phần tử nào")
else:
    mang = []
    for i in range(n):
        mang.append(int(input(f"Phần tử {i+1}: ")))

    for i in range(len(mang)):
        for j in range(i+1, len(mang)):
            if mang[i] < mang[j]:
                mang[i], mang[j] = mang[j], mang[i]
    for i in range(1, len(mang)):
        if mang[i] != mang[0]:
            print(mang[i])
            break
    else:
        print("Không tìm được số lớn thứ hai")
