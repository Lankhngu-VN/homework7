def sort(arr):
    even = sorted([x for x in arr if x % 2 == 0])          # Chẵn tăng dần
    odd = sorted([x for x in arr if x % 2 != 0], reverse=True)  # Lẻ giảm dần
    return even + odd
arr = list(map(int, input().split()))
print(sort(arr))