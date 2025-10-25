import monan
import hoadon

def hien_thi_menu():
    while True:
        print("===== QUẢN LÝ NHÀ HÀNG =====")
        print("1. Thêm món ăn")
        print("2. Xem danh sách món")
        print("3. Tìm món theo tên")
        print("4. Xóa món ăn")
        print("5. Gọi món và tính tiền")
        print("6. Thoát")

        chon = input("Chọn chức năng (1-6): ")

        if chon == '1':
            monan.them_mon()
        elif chon == '2':
            monan.xem_danh_sach()
        elif chon == '3':
            monan.tim_mon()
        elif chon == '4':
            monan.xoa_mon()
        elif chon == '5':
            hoadon.goi_mon()
        elif chon == '6':
            print("Tạm biệt!")
            break
        else:
            print("Chọn sai rồi, nhập lại đi!\n")
