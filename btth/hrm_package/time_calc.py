from datetime import datetime


def evaluate_flex_time(attendance_book):
    for employee in attendance_book:
        clock_in, clock_out = employee["times"]
        if clock_out is None:
            print(f"{employee['id']}  đang làm việc")
            continue
        start_time = datetime.strptime(clock_in, "%H:%M")
        end_time = datetime.strptime(clock_out, "%H:%M")
        latest_time = datetime.strptime("10:00", "%H:%M")
        if start_time > latest_time:
            print(f"{employee['id']}  vi phạm đến muộn quá 90 phút")
            continue
        total_hours = (end_time - start_time).seconds / 3600
        if total_hours < 9:
            print(f"{employee['id']} : vi phạm về sớm chưa hoàn thành đủ 9 tiếng bù giờ")
        else:
            print(f"{employee['id']} : Hợp lệ hoàn thành ca làm việc")
