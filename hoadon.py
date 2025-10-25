import monan

def goi_mon():
    if len(monan.ten_mon) == 0:
        print("Chưa có món nào để gọi!\n")
        return

    tong_tien = 0
    danh_sach_goi = []

    while True:
        print("\n--- GỌI MÓN ---")
        for i in range(len(monan.ten_mon)):
            print(f"{i+1}. {monan.ten_mon[i]} - {monan.gia_mon[i]} VND")

        chon = input("Chọn số món (0 để kết thúc): ")
        if chon == '0':
            break
        try:
            chon = int(chon)
            if 1 <= chon <= len(monan.ten_mon):
                so_luong = int(input("Nhập số lượng: "))
                tien = monan.gia_mon[chon-1] * so_luong
                tong_tien += tien
                danh_sach_goi.append((monan.ten_mon[chon-1], so_luong, tien))
            else:
                print("Không có món này!")
        except:
            print("Nhập sai, thử lại!")

    print("\n--- HÓA ĐƠN ---")
    for mon, sl, tien in danh_sach_goi:
        print(f"{mon} x{sl} = {tien} VND")
    print(f"TỔNG CỘNG: {tong_tien} VND\n")
