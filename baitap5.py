tong_doanh_thu = 0
tong_hoa_don = 0
so_hoa_don_lon = 0

while True:
    hoa_don = int(input("Nhập giá trị hóa đơn: "))

    tong_doanh_thu += hoa_don
    tong_hoa_don += 1

    if hoa_don >= 1000000:
        so_hoa_don_lon += 1

    lua_chon = input("Tiếp tục nhập? (C/K): ")

    if lua_chon == "K" or lua_chon == "k":
        break

if tong_hoa_don > 0:
    ty_le = (so_hoa_don_lon / tong_hoa_don) * 100
else:
    ty_le = 0

print("\n--- BÁO CÁO DOANH THU ---")
print("Tổng hóa đơn:", tong_hoa_don)
print("Tổng doanh thu:", tong_doanh_thu)
print("Số hóa đơn lớn:", so_hoa_don_lon)
print("Tỷ lệ hóa đơn lớn:", ty_le, "%")