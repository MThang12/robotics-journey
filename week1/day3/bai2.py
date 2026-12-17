# Bài 2: Giả lập cảm biến nhiệt độ và ghi ra temp.csv
# Kết quả mong đợi: dòng dữ liệu đầu tiên là 0.0,24.71

import csv
import random

random.seed(42)  # giữ nguyên để lần chạy nào cũng ra cùng bộ số

with open("temp.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["time", "value"])
    for i in range(100):
        t = 0.0      # TODO: thời gian của lần đo thứ i
        value = 0.0  # TODO: random.gauss(trung bình, độ lệch chuẩn)
        writer.writerow([f"{t:.1f}", f"{value:.2f}"])

print("Đã ghi temp.csv")
