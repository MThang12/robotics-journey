# Bài 4: Xử lý file không tồn tại và dữ liệu hỏng
# Kết quả mong đợi:
#   Không tìm thấy file: missing.csv
#   Đọc missing.csv: 0 mẫu
#   Đọc temp.csv: 100 mẫu
#   Dòng hỏng: 3 | TB: 25.35

import csv

from robot_utils import average


def read_values(path):
    """Đọc cột value. File không tồn tại thì in thông báo và trả về []."""
    # TODO: try mở và đọc file như Bài 3, except FileNotFoundError
    return []


def parse_line(line):
    """Đổi chuỗi sang float. Chuỗi hỏng thì trả về None."""
    # TODO: try float(line), except ValueError
    return None


print(f"Đọc missing.csv: {len(read_values('missing.csv'))} mẫu")
print(f"Đọc temp.csv: {len(read_values('temp.csv'))} mẫu")

raw = ["25.1", "24.8", "ERR", "", "26.0", "2x.4", "25.5"]
parsed = [parse_line(s) for s in raw]
good = []  # TODO: chỉ giữ các giá trị khác None (dùng "is not None")
print(f"Dòng hỏng: {len(raw) - len(good)} | TB: {average(good):.2f}")
