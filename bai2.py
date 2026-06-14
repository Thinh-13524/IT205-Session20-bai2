# Phân tích lỗi
# 1. Vì sao lỗi IndexError
# Dòng lỗi:
# r = p[2]
# Levi có 3 phần tử -> p[2] tồn tại
# SofM chỉ có 2 phần tử:
# ("SofM", 150)
# nên p[2] không tồn tại -> IndexError: tuple index out of range
# 2. Nếu sửa SofM thì Optimus lỗi gì
# Dữ liệu:
# ("Optimus", 100, "N/A")
# Dòng lỗi:
# int(r)
# Tương đương:
# int("N/A") -> ValueError
# vì "N/A" không chuyển được sang số nguyên
# 3. print("Đang xử lý:", p) giúp gì
# Giúp xác định bản ghi nào đang được xử lý trước khi chương trình bị sập
# Ví dụ:
# Đang xử lý: ('SofM', 150)
# -> biết lỗi nằm ở SofM
# 4. Đổi tên biến
# Cũ	Mới
# ds	player_records
# p	    record
# t	    name
# m	    matches
# r	    mmr
# b	    bonus

# Dữ liệu từ API: (Tên, Số trận, MMR)
player_records =  [
    ("Levi", 120, 2500),      # Dữ liệu chuẩn
    ("SofM", 150),            # Lỗi API: Bị thiếu mất trường MMR (Tuple chỉ có 2 phần tử)
    ("Optimus", 100, "N/A")   # Lỗi dữ liệu: Điểm MMR bị ghi chữ "N/A"
]

def calculate_bonus(matches, mmr):
    return (matches * 10) + (mmr * 0.5)

# Hàm xử lý dồn cục, không có cơ chế bẫy lỗi
def process_bonus(player_records):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    for record in player_records:
        name = record[0]
        try:
            matches = record[1]
            mmr = int(record[2])
            bonus = calculate_bonus(matches, mmr)
            print(f"Tuyển thủ {name} nhận được {bonus} RP")
        except IndexError:
            print(f"{name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue
        except ValueError:
            print(f"{name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue
# Chạy hệ thống
process_bonus(player_records)