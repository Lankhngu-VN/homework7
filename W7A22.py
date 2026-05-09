import collections
n = int(input("Nhap so luong ten: "))
names = []
for i in range(n):
    full_name = input().strip()
    first_name = full_name.split()[-1]
    names.append(first_name)
counter = collections.Counter(names)
max_count = max(counter.values())
ten = []
for name, count in counter.items():
    if count == max_count:
        ten.append(name)
ten.sort()
result = ten[0]
print(f"ten co so lan xuat hien nhieu nhat: {result}")
