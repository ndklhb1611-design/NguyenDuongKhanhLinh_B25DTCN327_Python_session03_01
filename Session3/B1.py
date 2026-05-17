mang = []
n = int(input("Nhập số phần tử: "))
for i in range(n):
    mang.append(int(input(f"Phần tử {i+1}: ")))

dem = 0
for x in mang:
    if x >= 10:
        print(x, end=" ")
        dem += 1

if dem == 0:
    print("Khong co so nao lon hon 10")
