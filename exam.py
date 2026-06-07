list_students = [
    {"id": "SV001", "name": "Nguyen Van A", "math": 8.5, "physics": 7.0, "chemistry": 9.0}
]

def avg_scr(student):
    return (student["math"] + student["physics"] + student["chemistry"]) / 3

def rank_student(student):
    avg_score = avg_scr(student)
    if avg_score >= 9:
        return "Xuất sắc"
    elif avg_score >= 8:
        return "Giỏi"
    elif avg_score >= 6.5:
        return "Khá"
    elif avg_score >= 5:
        return "Trung bình"
    else:
        return "Yếu"

def display_student(students):
    if len(students) == 0:
        print("Danh sách nhân viên hiện tại đang trống")
    else:
        print("Danh sách sinh viên")
        for student in students:
            print(f"id: {student["id"]} | Tên: {student["name"]} | Điểm toán: {student["math"]} | Điểm lý: {student["physics"]} | Điểm hóa: {student["chemistry"]} | Điểm trung bình: {avg_scr(student):.2f} | Học lực: {rank_student(student)}")

def validate_id(input_id):
    if input_id == "":
        print("Mã sinh viên không được để trống")
        return False
    # if duplicate_id(students, input_id) == True:
    #     print("Mã sinh viên đã tồn tại")
    #     continue
    return True
    

def duplicate_id(students, student_id):
    for index, student in enumerate(students):
        if student["id"] == student_id:
            return index
    
    return -1
    

def validate_name():
    while True:
        input_name = input("Nhập tên sinh viên: ")
        if input_name == "":
            print("Tên sinh viên không được để trống")
            continue
        return input_name
def input_score(input_score):
    try:
        input_score = float(input_score)
        if input_score < 0 or input_score > 10:
            print("Điểm không hợp lệ")
            return False
        else:
            return True
    except:
        return False
def add_student(students):
    # input_id = validate_id(students)
    while True:
        input_id = input("Nhập mã sinh viên: ").strip().upper()
        if validate_id(input_id) == True:
            if duplicate_id(students, input_id) != -1:
                print("Mã sinh viên đã tồn tại")
                continue
                # for student in students:
                #     find_id = student.index(input_id)
        break
        
    input_name = validate_name()
    while True:
        input_math = float(input("Nhập điểm toán: "))
        if input_score(input_math) == True:
            break
        
    while True:
        input_physics = float(input("Nhập điểm lý: "))
        if input_score(input_physics) == True:
            break
    while True:
        input_chemistry = float(input("Nhập điểm hóa: "))
        if input_score(input_chemistry) == True:
            break

    students.append(
        {
            "id": input_id,
            "name": input_name,
            "math": input_math,
            "physics": input_physics,
            "chemistry": input_chemistry
        }
    )
    print(f"Đã thêm thành công sinh viên: {input_id}")
def update_student(students):
    while True:
        update_id = input("Nhập mã sinh viên: ").strip().upper()
        if validate_id(update_id) == True:
            if duplicate_id(students, update_id) != -1:
                for student in students:
                    if student["id"] == update_id:
                        while True:
                            update_math = float(input("Nhập điểm toán: "))
                            if input_score(update_math) == True:
                                student["math"] = update_math
                                break
                            
                        while True:
                            update_physics = float(input("Nhập điểm lý: "))
                            if input_score(update_physics) == True:
                                student["physics"] = update_physics
                                break
                        while True:
                            update_chemistry = float(input("Nhập điểm hóa: "))
                            if input_score(update_chemistry) == True:
                                student["chemistry"] = update_chemistry
                                break
                        print(f"Đã cập nhật điểm thành công cho sinh viên {student["id"]}")
                        return
                else:
                    print("Không tìm thấy mã sinh viên")
                    return
            
            

def del_student(students):
    while True:
        del_id = input("Nhập mã sinh viên: ").strip().upper()
        if validate_id(del_id) == True:
            if duplicate_id(students, del_id) != -1:
                for student in students:
                    if student["id"] == del_id:
                        students.remove(student)
                        print(f"Đã xóa thành công sinh viên {student["id"]}")
                        return
            else:
                print("Mã sinh viên không tồn tại")
                return
            

def search_student(students):
    while True:
        sea_id = input("Nhập mã sinh viên: ").strip().upper()
        if validate_id(sea_id) == True:
            if duplicate_id(students, sea_id) != 1:
                for student in students:
                    if student["id"] == sea_id:
                        print(f"id: {student["id"]} | Tên: {student["name"]} | Điểm toán: {student["math"]} | Điểm lý: {student["physics"]} | Điểm hóa: {student["chemistry"]} | Điểm trung bình: {avg_scr(student):.2f} | Học lực: {rank_student(student)}")
                        return
            else:
                print("Mã sinh viên không tồn tại")
                return

def total_count_rank(students):
    count_xs = 0
    count_g = 0
    count_k = 0
    count_tb = 0
    count_y = 0

    for student in students:
        rank = rank_student(student)

        if rank == "Xuất sắc":
            count_xs += 1
        elif rank == "Giỏi":
            count_g += 1
        elif rank == "Khá":
            count_k += 1
        elif rank == "Trung bình":
            count_tb += 1
        else:
            count_y += 1

    print("=== THỐNG KÊ HỌC LỰC ===")
    print(f"Xuất sắc: {count_xs}")
    print(f"Giỏi: {count_g}")
    print(f"Khá: {count_k}")
    print(f"Trung bình: {count_tb}")
    print(f"Yếu: {count_y}")

def main():
    while True:
        print("""
MENU
1. Hiển thị danh sách sinh viên
2. Tiếp nhận sinh viên
3. Cập nhật kết quả học tập
4. Xoá sinh viên
5. Tìm kiếm sinh viên
6. Thống kê điểm TB
7. Thoát
""")
        choice  = input("Nhập lựa chọn của bạn: ")
        if not choice.isdigit():
            print("Nhập lựa chọn phải là số 1-6")
            continue
        choice = int(choice)

        match choice:
            case 1:
                display_student(list_students)

            case 2:
                add_student(list_students)
            case 3:
                update_student(list_students)
            case 4:
                del_student(list_students)
            case 5:
                search_student(list_students)
            case 6:
                total_count_rank(list_students)
            case 7:
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ")

main()