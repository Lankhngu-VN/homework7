n = list(map(int, input("nhap cac phan tu: ").split()))
def sum_k_digit(n, k):
    sum = 0
    for i in n:
        if len(str(i)) == k:   
            sum += i        
    return sum
k = int(input("nhap k: "))
print(sum_k_digit(n, k))