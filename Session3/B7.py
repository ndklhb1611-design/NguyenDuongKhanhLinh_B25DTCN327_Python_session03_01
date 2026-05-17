n = int(input("Nhập số phần tử n: "))

if n < 0:
    print("Số lượng phần tử không được nhỏ hơn 0")
elif n == 0:
    print("Không phải dãy số fibonacci")
else:
    mang = []
    for i in range(n):
        mang.append(int(input(f"Phần tử {i+1}: ")))

    la_fibo = True

    if mang[0] != 0:
        la_fibo = False
    if n >= 2 and mang[1] != 1:
        la_fibo = False

    if la_fibo:
        for i in range(2, n):
            if mang[i] != mang[i-1] + mang[i-2]:
                la_fibo = False
                break

    if la_fibo:
        print("Là dãy số fibonacci")
    else:
        print("Không phải dãy số fibonacci")
