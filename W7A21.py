def date_checker(N,T):
    so_ngay_moi_thang = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if T > 12 or T < 1:
        return "thang nay k ton tai"
    if N > so_ngay_moi_thang[T-1] or N < 1:
        return f"ngay {N} thang {T} k ton tai"
    ngaythu = sum(so_ngay_moi_thang[:T-1]) + N
    return f"ngay thu {ngaythu} trong nam"
N = int(input("nhap ngay: "))
T = int(input("nhap thang: "))
print(date_checker(N,T))