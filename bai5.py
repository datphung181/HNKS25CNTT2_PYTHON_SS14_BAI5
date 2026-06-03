student_records = [
    {
        "student_id": "RA01",
        "name": "Nguyễn Văn Code",
        "current_points": 1500,
        "spent_points": 500,
        "refunded_points": 0,
        "multiplier": 1.0
    },
    {
        "student_id": "RA02",
        "name": "Trần Thị Bug",
        "current_points": 800,
        "spent_points": 1200,
        "refunded_points": 100,
        "multiplier": 1.5
    },
    {
        "student_id": "RA03",
        "name": "Lê Văn Fix",
        "current_points": 300,
        "spent_points": 0,
        "refunded_points": 0,
        "multiplier": 2.0
    }
]


def isplay_statements(records):
    if not records:
        print("Danh sách trống")
        return
    
    for index, user in enumerate(records, start=1):
        if user['current_points'] < 500:
            status = "Cần tích lũy thêm "
        elif user['current_points'] <= 1500:
            status = "Thành viên tiềm năng "
        else: 
            status = "Thành viên ưu tú "
        print(f"{index}. Mã: {user['student_id']} | Tên: {user['name']} | Hiện có: {user['current_points']} | Đã tiêu: {user['spent_points']} | Hoàn trả: {user['refunded_points']} | Hệ số: x{user['multiplier']} | Trạng thái: {status} ")


def find_student_by_id(id_input, student_list):
    if not student_list:
        print("Danh sách đang trống!!!!")
        return
    for index, stu in enumerate(student_list):
        if stu['student_id'] == id_input:
            return index

    return False

def input_point(point):
    if not point.isdigit():
        print("Hãy nhập số cho điểm")
        return False
    elif int(point) <= 0:
        print("Điểm phải là số dương")
        return False

def redeem_rewards(records):
    id_input = input("Nhập mã học viên đổi quà: ").strip().upper()
    if find_student_by_id(id_input, records) is False:
        print(f"Không tìm thấy học viên mang mã {id_input}!!")
        return 
    index = find_student_by_id(id_input, records)
    point_inp = input("Nhập số điểm cần tiêu: ")
    if input_point(point_inp) == False:
        return
    elif int(point_inp) > records[index]['current_points']:
        print("Số dư điểm không đủ để thực hiện giao dịch!")
        return
    point_inp = int(point_inp)
    records[index]['current_points'] = records[index]['current_points'] - point_inp
    records[index]['spent_points'] = records[index]['spent_points'] + point_inp
    
    print(f">> Giao dịch thành công! '{records[index]['name']}' đã tiêu {point_inp} điểm. Số dư còn lại: {records[index]['current_points']} điểm.")


def appeal_score(records):
    id_input = input("Nhập mã học viên: ").strip().upper()
    if find_student_by_id(id_input, records) is False:
        print(f"Không tìm thấy học viên mang mã {id_input}!!")
        return 
    index = find_student_by_id(id_input, records)
    point_inp = input("Nhập số điểm cần hoàn: ")
    if input_point(point_inp) == False:
        return
    elif int(point_inp) > records[index]['spent_points']:
        print("Số điểm hoàn không được vượt quá số điểm đã tiêu!")
        return
    point_inp = int(point_inp)
    records[index]['current_points'] = records[index]['current_points'] + point_inp
    records[index]['refunded_points'] = records[index]['refunded_points'] + point_inp
    records[index]['spent_points'] = records[index]['spent_points'] - point_inp
    print(f">> Hoàn điểm thành công! '{records[index]['name']}' được cộng lại {point_inp} điểm.")


def activate_multiplier(records):
    id_input = input("Nhập mã học viên: ").strip().upper()
    if find_student_by_id(id_input, records) is False:
        print(f"Không tìm thấy học viên mang mã {id_input}!!")
        return 
    index = find_student_by_id(id_input, records)
    multiplier = input("Nhập hệ số nhân mới (1.0 - 3.0): ")
    if not multiplier.replace(".", "").isdigit() or multiplier.count(".") > 1:
        print("Vui lòng nhập số thực")
        return
    elif float(multiplier) < 1 or float(multiplier) > 3:
        print("Hệ số không hợp lệ")
        return
    
    records[index]['multiplier'] = multiplier
    print(f">> Đã kích hoạt hệ số x{multiplier} cho học viên '{records[index]['name']}'.")
    
    
def grade_assignment(records):
    id_input = input("Nhập mã học viên: ").strip().upper()
    if find_student_by_id(id_input, records) is False:
        print(f"Không tìm thấy học viên mang mã {id_input}!!")
        return 
    index = find_student_by_id(id_input, records)
    point = input("Nhập số điểm gốc đạt được: ")
    if input_point(point) == False:
        return
    point = int(point)
    point = point * records[index]['multiplier']
    records[index]['current_points'] += point
    print(f">> Hệ số hiện tại của '{records[index]['name']}' là x{records[index]['multiplier']}. Điểm thực nhận: {point}.")
    print(f">> Đã cộng {point} điểm vào tài khoản!")
    
while True:
    choice = input('''
===== HỆ THỐNG NGÂN HÀNG ĐIỂM SỐ RIKKEI ACADEMY =====
1. Hiển thị sao kê điểm số
2. Đổi điểm lấy phần thưởng
3. Phúc khảo bài thi (Hoàn điểm)
4. Kích hoạt (Hệ số nhân điểm)
5. Chấm bài (thêm điểm)
6. Thoát chương trình
=====================================================
Mời bạn nhập lựa chọn: ''')
    
    match choice:
        case '1':
            isplay_statements(student_records)
        case '2':
            redeem_rewards(student_records)
        case '3':
            appeal_score(student_records)
        case '4':
            activate_multiplier(student_records)
        case '5':
            grade_assignment(student_records)
        case '6':
            print("Chào tạm biệt!!!!")
            break
        case _:
            print("Lỗi cú pháp")