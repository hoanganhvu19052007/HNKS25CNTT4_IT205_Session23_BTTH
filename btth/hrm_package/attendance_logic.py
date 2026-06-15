def clock_in(attendance_book):
    employee_id = input("Nhập mã nhân viên: ")
    for employee in attendance_book:
        if employee["id"] == employee_id:
            print("Mã nhân viên đã tồn tại")
            return
    employee_name = input("Nhập tên nhân viên: ")
    check_in_time = input("Nhập giờ vào (HH:MM): ")
    attendance_book.append(
        {"id": employee_id, "name": employee_name, "times": (check_in_time, None)}
    )
    print(f"Thành công: đã ghi nhận {employee_id} chấm công vào lúc {check_in_time}")


def clock_out(attendance_book):
    employee_id = input("Nhập mã nhân viên: ")
    check_out_time = input("Nhập giờ ra (HH:MM): ")
    for employee in attendance_book:
        if employee["id"] == employee_id:
            old_clock_in = employee["times"][0]
            employee["times"] = (old_clock_in, check_out_time)
            print(f"Nhành công đã ghi nhận giờ ra cho {employee_id}")
            return
    print("Nhông tìm thấy nhân viên")
