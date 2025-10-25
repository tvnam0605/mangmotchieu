ten_mon = []
gia_mon = []

def them_mon():
    ten = input("Nhập tên món: ")
    gia = float(input("Nhập giá món: "))
    ten_mon.append(ten)
    gia_mon.append(gia)
    print(">> Đã thêm món thành công!\n")

def xem_danh_sach():
    if len(ten_mon) == 0:
        print("Chưa có món nào!\n")
    else:
        print("\n--- DANH SÁCH MÓN ĂN ---")
        for i in range(len(ten_mon)):
            print(f"{i+1}. {ten_mon[i]} - {gia_mon[i]} VND")
        print()

def tim_mon():
    ten = input("Nhập tên món cần tìm: ")
    tim_thay = False
    for i in range(len(ten_mon)):
        if ten_mon[i].lower() == ten.lower():
            print(f"{ten_mon[i]} - {gia_mon[i]} VND\n")
            tim_thay = True
            break
    if not tim_thay:
        print("Không tìm thấy món!\n")

def xoa_mon():
    ten = input("Nhập tên món cần xóa: ")
    for i in range(len(ten_mon)):
        if ten_mon[i].lower() == ten.lower():
            del ten_mon[i]
            del gia_mon[i]
            print(">> Đã xóa món!\n")
            return
    print("Không tìm thấy món để xóa!\n")
