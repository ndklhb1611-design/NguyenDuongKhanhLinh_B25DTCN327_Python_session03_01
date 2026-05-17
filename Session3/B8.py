def la_nguyen_to(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

mang = []

while True:
    print("\n================== MENU ===================")
    print("  1. Nhập số phần tử cần nhập và giá trị các phần tử")
    print("  2. In ra giá trị các phần tử đang quản lý")
    print("  3. In ra giá trị các phần tử chẵn và tính tổng")
    print("  4. In ra giá trị lớn nhất và nhỏ nhất trong mảng")
    print("  5. In ra các phần tử là số nguyên tố và tính tổng")
    print("  6. Nhập vào một số và thống kê trong mảng")
    print("  7. Thêm một phần tử vào vị trí chỉ định")
    print("  8. Thoát")
    print("============================================")

    chon = input("  Lựa chọn của bạn: ")

    if chon == "1":
        mang = []
        n = int(input("Nhập số phần tử: "))
        for i in range(n):
            mang.append(int(input(f"  Phần tử {i+1}: ")))
        print("Nhập mảng thành công!")

    elif chon == "2":
        if len(mang) == 0:
            print("Mảng đang trống!")
        else:
            print("Các phần tử:", mang)

    elif chon == "3":
        if len(mang) == 0:
            print("Mảng đang trống!")
        else:
            tong = 0
            dem = 0
            for x in mang:
                if x % 2 == 0:
                    print(x, end=" ")
                    tong += x
                    dem += 1
            if dem == 0:
                print("Không có phần tử chẵn")
            else:
                print()
                print("Tổng các phần tử chẵn:", tong)

    elif chon == "4":
        if len(mang) == 0:
            print("Mảng đang trống!")
        else:
            lon = mang[0]
            nho = mang[0]
            for x in mang:
                if x > lon:
                    lon = x
                if x < nho:
                    nho = x
            print("Giá trị lớn nhất:", lon)
            print("Giá trị nhỏ nhất:", nho)

    elif chon == "5":
        if len(mang) == 0:
            print("Mảng đang trống!")
        else:
            tong = 0
            dem = 0
            for x in mang:
                if la_nguyen_to(x):
                    print(x, end=" ")
                    tong += x
                    dem += 1
            if dem == 0:
                print("Không có số nguyên tố")
            else:
                print()
                print("Tổng các số nguyên tố:", tong)

    elif chon == "6":
        if len(mang) == 0:
            print("Mảng đang trống!")
        else:
            so = int(input("Nhập số cần thống kê: "))
            dem = 0
            for x in mang:
                if x == so:
                    dem += 1
            print(f"Số {so} xuất hiện {dem} lần trong mảng")

    elif chon == "7":
        gt = int(input("Nhập giá trị cần thêm: "))
        vt = int(input(f"Nhập vị trí (0 đến {len(mang)}): "))
        if 0 <= vt <= len(mang):
            mang.insert(vt, gt)
            print(f"Đã thêm {gt} vào vị trí {vt}")
        else:
            print("Vị trí không hợp lệ!")

    elif chon == "8":
        print("Tạm biệt!")
        break

    else:
        print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 8.")
