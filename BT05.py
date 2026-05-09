#Nhập chuỗi từ bàn phím (ví dụ: "1" hoặc "0")
chuoi_nhap = input("Nhập một số (0 hoặc 1): ")

gia_tri_bool = bool(int(chuoi_nhap))

print(f"Giá trị boolean sau khi chuyển đổi là: {gia_tri_bool}")