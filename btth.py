# =============================================================================
# HỆ THỐNG QUẢN LÝ ĐIỂM SỐ - GRADE MANAGEMENT SYSTEM
# =============================================================================
# Cấu trúc dữ liệu:
#   grade_book : list[dict]  — danh sách hồ sơ học sinh
#   Mỗi dict   : { "id": str, "name": str, "info": tuple(math, english) }
#   info là Tuple (immutable) → khi cập nhật phải ghi đè bằng Tuple mới
# =============================================================================

# --- Dữ liệu khởi tạo mẫu ---
grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B",   "info": (6.0, 9.0)}
]


# =============================================================================
# HÀM PHỤ TRỢ: find_student_index
# Mục đích: Tìm vị trí (index) của học sinh trong list theo ID.
# Dùng chung cho chức năng 3 và 4 để tránh lặp logic tìm kiếm.
# Trả về: index (int) nếu tìm thấy, -1 nếu không tồn tại.
# =============================================================================
def find_student_index(book, student_id):
    for i, student in enumerate(book):
        if student["id"] == student_id:
            return i
    return -1


# =============================================================================
# CHỨC NĂNG 1: Xem bảng điểm học sinh
# Input : book (list[dict])
# Output: In bảng điểm ra console, tự tính ĐTB = (Toán + Anh) / 2
# =============================================================================
def display_grades(book):
    print("\n--- BẢNG ĐIỂM HỌC SINH ---")

    # Định dạng header bảng
    header = f"{'Mã SV':<6} | {'Tên Học Sinh':<20} | {'Điểm Toán':<9} | {'Điểm Anh':<8} | ĐTB"
    separator = "-" * 67

    print(header)
    print(separator)

    if not book:
        print("Danh sách học sinh trống.")
    else:
        for student in book:
            math_score, eng_score = student["info"]       # Giải nén Tuple
            avg = (math_score + eng_score) / 2            # Tính điểm trung bình
            print(
                f"{student['id']:<6} | "
                f"{student['name']:<20} | "
                f"{math_score:<9} | "
                f"{eng_score:<8} | "
                f"{avg:.2f}"
            )

    print(separator)


# =============================================================================
# CHỨC NĂNG 2: Thêm hồ sơ học sinh mới
# Input : book (list[dict]) + nhập từ bàn phím (id, name, math, english)
# Output: Thêm 1 dict mới vào book; điểm số lưu dưới dạng Tuple
# Edge  : ID trùng → báo lỗi, điểm nhập sai kiểu → báo lỗi
# =============================================================================
def add_student(book):
    print()

    # Vòng lặp cho phép nhập lại nếu ID trùng
    while True:
        student_id = input("Nhập mã học sinh mới: ").strip().upper()

        if find_student_index(book, student_id) != -1:
            # ID đã tồn tại → thông báo và cho nhập lại
            print(f"Lỗi: Mã học sinh {student_id} đã tồn tại! Vui lòng nhập mã khác.")
        else:
            break  # ID hợp lệ → thoát vòng lặp

    name = input("Nhập tên học sinh: ").strip()

    # Validate điểm Toán
    try:
        math_score = float(input("Nhập điểm Toán: ").strip())
    except ValueError:
        print("Lỗi: Điểm Toán phải là số hợp lệ!")
        return

    # Validate điểm Anh
    try:
        eng_score = float(input("Nhập điểm Anh: ").strip())
    except ValueError:
        print("Lỗi: Điểm Anh phải là số hợp lệ!")
        return

    # Tạo Tuple điểm số và thêm dict mới vào danh sách
    new_student = {
        "id": student_id,
        "name": name,
        "info": (math_score, eng_score)   # Lưu điểm dưới dạng Tuple
    }
    book.append(new_student)

    print(f"Thành công: Đã thêm học sinh {student_id} vào hệ thống!")


# =============================================================================
# CHỨC NĂNG 3: Cập nhật điểm số
# Input : book (list[dict]) + nhập từ bàn phím (id, math mới, english mới)
# Output: Ghi đè Tuple "info" bằng Tuple mới (vì Tuple là immutable)
# Lưu ý: KHÔNG thể sửa info[0] trực tiếp → phải tạo Tuple hoàn toàn mới
# =============================================================================
def update_scores(book):
    print()

    student_id = input("Nhập mã học sinh cần cập nhật: ").strip().upper()

    index = find_student_index(book, student_id)
    if index == -1:
        print(f"Lỗi: Không tìm thấy học sinh có mã {student_id}!")
        return

    # Validate điểm Toán mới
    try:
        new_math = float(input("Nhập điểm Toán mới: ").strip())
    except ValueError:
        print("Lỗi: Điểm Toán phải là số hợp lệ!")
        return

    # Validate điểm Anh mới
    try:
        new_eng = float(input("Nhập điểm Anh mới: ").strip())
    except ValueError:
        print("Lỗi: Điểm Anh phải là số hợp lệ!")
        return

    # Tuple là immutable → không thể sửa info[0] = 9.5 (sẽ báo TypeError)
    # Giải pháp: ghi đè toàn bộ key "info" bằng một Tuple mới hoàn toàn
    book[index]["info"] = (new_math, new_eng)

    print(f"Thành công: Đã cập nhật điểm cho học sinh {student_id}!")


# =============================================================================
# CHỨC NĂNG 4: Xóa hồ sơ học sinh
# Input : book (list[dict]) + nhập từ bàn phím (id)
# Output: Xóa dict chứa ID đó khỏi list; báo lỗi nếu không tìm thấy
# =============================================================================
def delete_student(book):
    print()

    student_id = input("Nhập mã học sinh cần xóa: ").strip().upper()

    index = find_student_index(book, student_id)
    if index == -1:
        print(f"Lỗi: Không tìm thấy học sinh có mã {student_id}!")
        return

    # Xóa phần tử tại index tìm được
    book.pop(index)

    print(f"Thành công: Đã xóa hồ sơ học sinh {student_id} khỏi hệ thống!")


# =============================================================================
# HÀM MAIN: Menu điều hướng
# Chỉ chứa vòng lặp menu và lời gọi các hàm chức năng.
# Toàn bộ logic nghiệp vụ đã được tách vào các hàm riêng bên trên.
# =============================================================================
def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===")
        print("1. Xem bảng điểm học sinh")
        print("2. Thêm hồ sơ học sinh mới")
        print("3. Cập nhật điểm số")
        print("4. Xóa hồ sơ học sinh")
        print("5. Thoát chương trình")
        print("=" * 32)

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_grades(grade_book)

        elif choice == "2":
            add_student(grade_book)

        elif choice == "3":
            update_scores(grade_book)

        elif choice == "4":
            delete_student(grade_book)

        elif choice == "5":
            # Thoát vòng lặp while, kết thúc chương trình
            print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
            break

        else:
            print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 5.")


# =============================================================================
# ENTRY POINT — menu điều hướng chỉ chạy khi gọi trực tiếp file này
# =============================================================================
if __name__ == "__main__":
    main()
