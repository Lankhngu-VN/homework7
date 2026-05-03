import collections
def check(arr):
    counts = collections.Counter(arr)
    y = 0
    for x, count in counts.items():
        if count >= x:
            y += count - x
        else:
            y += count
    if y == 0:
        print("mang dep")
    else:
        print("mang xau")
        print(f"can xoa y = {y} phan tu")
    return y
arr = list(map(int, input().split()))
print(check(arr))
