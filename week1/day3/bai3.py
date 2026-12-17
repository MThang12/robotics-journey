# Bài 3: Đọc temp.csv và lọc dữ liệu (cần làm xong Bài 1 và Bài 2)
# Kết quả mong đợi:
#   Số mẫu: 100
#   TB: 25.12 | min: 19.76 | max: 29.67
#   Số mẫu > 27 độ: 10

import csv

from robot_utils import average

HOT = 27

values = []
with open("temp.csv", newline="") as f:
    for row in csv.DictReader(f):
        pass  # TODO: đổi row["value"] sang float rồi append vào values

hot = []  # TODO: dùng list comprehension lấy các giá trị > HOT

print(f"Số mẫu: {len(values)}")
if len(values) > 0:
    print(f"TB: {average(values):.2f} | min: {min(values)} | max: {max(values)}")
print(f"Số mẫu > {HOT} độ: {len(hot)}")
