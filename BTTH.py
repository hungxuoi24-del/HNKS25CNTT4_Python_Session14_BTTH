grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

# CHỨC NĂNG 1:
def display_grades(book):
    if not book:
        print("Danh sách trống!")
    else:
        print()
        print("-- BẢNG ĐIỂM HỌC SINH ---")
        print(f"{'Mã SV':<5} | {'Tên Học Sinh':<15} | {'Điểm Toán':<15} | {'Điểm Anh':<15} | {'ĐTB':<10}")
        print("-"*70)
        for student in book:
            math_score, english_score = student["info"]
            student_id = student["id"]
            student_name = student["name"]
            avg_score = (math_score + english_score) / 2
            print(f"{student_id:<5} | {student_name:<15} | {math_score:<15} | {english_score:<15} | {avg_score:<10}")

        print("-"*70)

# CHỨC NĂNG 2:
def add_student(book):
    while True: 
        id_input = input("\nNhập mã học sinh mới: ").strip().upper()
        if not id_input:
            print("Mã học sinh không được để trống!")
        else:
            break
    
    for student in book:
        if id_input == student["id"]:
            print("Mã học sinh đã tồn tại! Vui lòng nhập mã khác.")
    else:
        # Nhập tên
        while True:
            student_name = input("Nhập tên học sinh: ").strip().title()
            if not student_name:
                print("Tên học sinh không được để trống!")
            else:
                break

        # Nhập điểm toán
        while True:
            math_score = float(input("Nhập điểm Toán: "))
            if math_score < 0 or math_score > 10 or not math_score:
                print("Điểm toán không hợp lệ! Vui lòng nhập lại")
            else: 
                break
        
        # Nhập điểm tiếng anh
        while True:
            english_score = float(input("Nhập điểm Anh: "))
            if english_score < 0 or english_score > 10 or not english_score:
                print("Điểm tiếng không hợp lệ! Vui lòng nhập lại")
            else:
                break

        new_student = {
            "id": id_input,
            "name": student_name,
            "info": (math_score, english_score)
        }
        book.append(new_student)
        print(f"Thành công: Đã thêm học sinh {id_input} vào hệ thống!")

# CHỨC NĂNG 3:
def update_scores(book):
    while True:
        id_input = input("\nNhập mã học sinh cần cập nhật: ").strip().upper()
        if not id_input:
            print("Mã học sinh không được để trống!")
        else:
            break
    
    for student in book:
        if id_input == student["id"]:
            while True:
                new_math = float(input("Nhập điểm toán mới: "))
                if new_math < 0 or new_math > 10 or not new_math:
                    print("Điểm cần cập nhật không hợp lệ!")
                else:
                    break
            
            while True:
                new_english = float(input("Nhập điểm tiếng anh cập nhật: "))
                if new_english < 0 or new_english > 10 or not new_english:
                    print("Điểm cần cập nhật không hợp lệ!")
                else:
                    break
            
            student["info"] = (new_math, new_english)
            print(f"Thành công: Đã cập nhật điểm cho học sinh {id_input}!")
            break
    else:
        print("Mã sinh viên không tồn tại!")   

# CHỨC NĂNG 4:
def delete_student(book):
    while True:
        id_input = input("\nNhập mã học sinh cần xóa: ").strip().upper()
        if not id_input:
            print("Mã sinh viên không được để trống!")
        else:
            break
    
    for student in book:
        if id_input == student["id"]:
            book.remove(student)
            print(f"Thành công: Đã xóa hồ sơ học sinh {id_input} khỏi hệ thống!")
            break
    else:
        print("Mã học sinh không tồn tại!")

# MENU 
def main():
    choice = ""
    while choice != "5":
        print()
        print("=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ === ")
        print("1. Xem bảng điểm học sinh")
        print("2. Thêm hồ sơ học sinh mới")
        print("3. Cập nhật điểm số")
        print("4. Xóa hồ sơ học sinh")
        print("5. Thoát chương trình")
        print("="*30)
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                display_grades(grade_book)
            case "2":
                add_student(grade_book)
            case "3":
                update_scores(grade_book)
            case "4":
                delete_student(grade_book)
            case "5":
                print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
            case _:
                print("Lựa chọn không hợp lệ!")

