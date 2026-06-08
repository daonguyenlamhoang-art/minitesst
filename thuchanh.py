list = [
    {
        "id" : "CT007",
        "name": "Nguyen Quang Hai",
        "sotranthidau": 10,
        "score": 5,
        "kientao": 4,
        "hieusuat": 10,
        "phanloai": "xuatsac"
    }
]
# hiển thị case 1
def hien_thi(list_cau_thu):
    if len(list_cau_thu) == 0:
        print("Danh sách rỗng")
        return
    for index,value in enumerate (list, start= 1):
        print(f"STT: {index} | id: {value["id"]} | Tên: {value["name"]} | Số trận thi đấu: {value["sotranthidau"]} | Bàn Thắng: {value["score"]} | Kiến Tạo: {value["kientao"]} | Hiệu Suất: {value["hieusuat"]} | Phân Loại: {value["phanloai"]} ")
        
# Tính điểm hiệu suất
def hieu_suat(a,b,c):
    hieusuat = (int(a) * 1) + (int(b) * 3) + (int(c) * 2)
    return hieusuat

# Phân loại cầu thủ
def phan_loai(hieusuat):
    if hieusuat < 15:
        return "Cần thanh lý / Cho mượn"
    elif 15<=hieusuat<30:
        return "Dự bị chiến lược"
    elif 30<=hieusuat<50:
        return "Trụ cột đội bóng"
    else:
        return "Ngôi sao đẳng cấp"

# check số trận nằm trong khoảng 0 - 50
def check(so_tran):
    if int(so_tran) < 0 or int(so_tran) > 50:
        return False
    if not so_tran.isdigit():
        return False
    return True

# check bàn thắng và số kiến tạo
def check(kiem_tra):
    if int(kiem_tra) < 0:
        return False
    if not kiem_tra.isdigit():
        return False
    return True

# Thêm vào dsach
def add_player(list_cau_thu):
    while True:
        ma_new = input("Mời nhập ID: ")
        if ma_new == "":
            print("Mã Không Được Để Rỗng")
            continue
        flag = 1
        for value in list_cau_thu:
            if ma_new == value["id"]:
                flag = 0
                break
        if flag==0:
            print("Mã đã tồn taị hãy nhập lại")
            continue

        while True:
            new_name = input("Mời người dùng nhập tên cầu thủ: ")
            if new_name == "":
                print("Tên không được để trống")
                continue
            while True:
                new_so_tran = input("Mời người dùng nhập số trận: ")
                if check(new_so_tran) == False:
                    print("Yêu cầu nhập lại")
                    continue
                break
            while True:
                new_score = input("Mời người dùng nhập số bàn thắng: ")
                if check(new_score) == False:
                    print("Yêu cầu nhập lại")
                    continue
                break
            while True:
                new_kien_tao = input("Mời người dùng nhập số kiến tạo: ")
                if check(new_kien_tao) == False:
                    print("Yêu cầu nhập lại")
                    continue
                break
            gia_tri_hieu_suat = hieu_suat(new_so_tran,new_score,new_kien_tao),
            gia_tri_phan_loai = phan_loai(gia_tri_hieu_suat[0])
            print(gia_tri_hieu_suat)
            list_cau_thu.append({
                "id": ma_new,
                "name": new_name,
                "sotranthidau": new_so_tran,
                "score": new_score,
                "kientao": new_kien_tao,
                "hieusuat": gia_tri_hieu_suat[0],
                "phanloai": gia_tri_phan_loai
            })
            print("Đã Thêm Thành Công")
            break
        break
            

    


def main():
    while True:
        choice = int(input('''
        1. Hiển thị danh sách
        2. Tiếp nhận cầu thủ mới
        3. Cập nhật thông tin và chỉ số
        4. Xoá cầu thủ
        5. Tìm kiếm cầu thủ
        6. Thống kê phân loại cầu thủ
        7. Đánh giá phong độ tự động
        8. Thoát chương trình
        
        Mời chọn 1-8: 
'''))
        match choice:
            case 1:
                hien_thi(list)
            case 2:
                add_player(list)
            case 8:
                print("Tạm Biệt")

main()