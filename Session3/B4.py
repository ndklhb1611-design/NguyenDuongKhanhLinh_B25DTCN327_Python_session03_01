n = int(input("Nhập số phần tử n: "))

mang = []
for i in range(n):
    mang.append(input(f"Ký tự {i+1}: "))

dem = 0
for c in mang:
    if c.isdigit():
        print(c, end=" ")
        dem += 1

if dem == 0:
    print("Không có ký tự số")
