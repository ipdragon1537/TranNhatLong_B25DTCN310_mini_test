
import json
def load_data():
    try:
        with open("data.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except:
        return []
def save_data(student_list):
    with open("data.json", "w", encoding="utf-8") as file:
        json.dump(student_list, file, ensure_ascii=False, indent=4)
def calculate_average(student):
    return round((student["math"] + student["physics"] + student["chemistry"]) / 3, 2)
def classify_student(average):
    if average < 5:
        return "Yeu"
    elif average < 7:
        return "Trung Binh"
    elif average < 8:
        return "Kha"
    else:
        return "Gioi"
def input_score(subject):
    while True:
        try:
            score = float(input(f"Nhập điểm {subject}: "))
            if 0 <= score <= 10:
                return score
            print("Điểm phải nằm trong khoảng từ 0 đến 10!")
        except ValueError:
            print("Vui lòng nhập số hợp lệ!")
def display_students(student_list):
    if len(student_list) == 0:
        print("Danh sách sinh viên trống!")
        return
    print("-" * 100)
    print(
        f"{'Mã SV':<10}"
        f"{'Tên':<25}"
        f"{'Toán':<10}"
        f"{'Lý':<10}"
        f"{'Hóa':<10}"
        f"{'ĐTB':<10}"
        f"{'Xếp loại':<15}"
    )
    print("-" * 100)

    for student in student_list:
        print(
            f"{student['student_id']:<10}"
            f"{student['name']:<25}"
            f"{student['math']:<10}"
            f"{student['physics']:<10}"
            f"{student['chemistry']:<10}"
            f"{student['average']:<10}"
            f"{student['classification']:<15}"
        )

def add_student(student_list):
    print("\n=== THÊM SINH VIÊN ===")
    student_id = input("Nhập mã sinh viên: ").strip().upper()
    for student in student_list:
        if student["student_id"] == student_id:
            print("Mã sinh viên đã tồn tại!")
            return
    name = input("Nhập tên sinh viên: ").strip()
    math = input_score("Toán")
    physics = input_score("Lý")
    chemistry = input_score("Hóa")
    average = round((math + physics + chemistry) / 3, 2)
    new_student = {
        "student_id": student_id,
        "name": name,
        "math": math,
        "physics": physics,
        "chemistry": chemistry,
        "average": average,
        "classification": classify_student(average)
    }
    student_list.append(new_student)
    save_data(student_list)
    print("Thêm sinh viên thành công!")

def update_student(student_list):
    print("\n=== CẬP NHẬT SINH VIÊN ===")
    student_id = input("Nhập mã sinh viên cần sửa: ").strip().upper()
    for student in student_list:
        if student["student_id"] == student_id:
            student["math"] = input_score("Toán")
            student["physics"] = input_score("Lý")
            student["chemistry"] = input_score("Hóa")
            student["average"] = calculate_average(student)
            student["classification"] = classify_student(student["average"])
            save_data(student_list)
            print("Cập nhật thành công!")
            return
    print("Không tìm thấy sinh viên!")
def delete_student(student_list):
    print("\n=== XÓA SINH VIÊN ===")
    student_id = input("Nhập mã sinh viên cần xóa: ").strip().upper()
    for student in student_list:
        if student["student_id"] == student_id:
            confirm = input("Bạn có chắc muốn xóa? (Y/N): ").upper()
            if confirm == "Y":
                student_list.remove(student)
                save_data(student_list)
                print("Xóa thành công!")
            return
    print("Không tìm thấy sinh viên!")
def search_student(student_list):
    print("\n=== TÌM KIẾM SINH VIÊN ===")
    keyword = input("Nhập mã sinh viên hoặc tên: ").lower()
    result = []
    for student in student_list:
        if (keyword in student["student_id"].lower()or keyword in student["name"].lower()):
            result.append(student)
    if len(result) == 0:
        print("Không tìm thấy sinh viên!")
    else:
        display_students(result)

def sort_students(student_list):
    print("\n=== SẮP XẾP SINH VIÊN ===")
    print("1. Điểm trung bình giảm dần")
    print("2. Tên tăng dần (A-Z)")
    choice = input("Nhập lựa chọn: ")
    if choice == "1":
        student_list.sort(key=lambda student: student["average"],reverse=True)
        print("Đã sắp xếp theo điểm trung bình giảm dần!")
    elif choice == "2":
        student_list.sort(key=lambda student: student["name"].lower())
        print("Đã sắp xếp theo tên A-Z!")
    else:
        print("Lựa chọn không hợp lệ!")
        return
    save_data(student_list)
def statistics(student_list):
    excellent = 0
    good = 0
    average = 0
    weak = 0
    for student in student_list:
        match student["classification"]:
            case "Gioi":
                excellent += 1
            case "Kha":
                good += 1
            case "Trung Binh":
                average += 1
            case "Yeu":
                weak += 1
    print("\n=== THỐNG KÊ HỌC LỰC ===")
    print(f"Sinh viên Giỏi: {excellent}")
    print(f"Sinh viên Khá: {good}")
    print(f"Sinh viên Trung Bình: {average}")
    print(f"Sinh viên Yếu: {weak}")
def highest_lowest_student(student_list):
    if len(student_list) == 0:
        print("Danh sách sinh viên trống!")
        return
    highest = max(student_list,key=lambda student: student["average"])
    lowest = min(student_list,key=lambda student: student["average"])
    print("\n=== SINH VIÊN ĐIỂM CAO NHẤT ===")
    display_students([highest])
    print("\n=== SINH VIÊN ĐIỂM THẤP NHẤT ===")
    display_students([lowest])
def classify_all_students(student_list):
    print("\n=== PHÂN LOẠI HỌC LỰC ===")
    for student in student_list:
        print(f"{student['student_id']} - {student['name']} - {student['classification']}")
def main():
    student_list = load_data()
    while True:
        print("\n========== QUẢN LÝ SINH VIÊN ==========")
        print("1. Hiển thị danh sách sinh viên")
        print("2. Thêm mới sinh viên")
        print("3. Cập nhật thông tin sinh viên")
        print("4. Xóa sinh viên")
        print("5. Tìm kiếm sinh viên")
        print("6. Sắp xếp danh sách sinh viên")
        print("7. Thống kê điểm trung bình")
        print("8. Liệt kê sinh viên cao nhất / thấp nhất")
        print("9. Phân loại học lực sinh viên")
        print("10. Thoát")
        choice = input("Nhập lựa chọn: ")
        match choice:
            case "1":
                student_list = load_data()
                display_students(student_list)
            case "2":
                add_student(student_list)
            case "3":
                update_student(student_list)
            case "4":
                delete_student(student_list)
            case "5":
                search_student(student_list)
            case "6":
                sort_students(student_list)
            case "7":
                statistics(student_list)
            case "8":
                highest_lowest_student(student_list)
            case "9":
                classify_all_students(student_list)
            case "10":
                print("Cảm ơn bạn đã sử dụng chương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")
main()
