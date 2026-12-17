# Bài 1: Chạy thử module robot_utils
# File này không cần sửa. Hãy viết code trong robot_utils.py
# Kết quả mong đợi: 0.3456 | 144.7 | 2.0 | 0.0

from robot_utils import average, mps_to_rpm, rpm_to_mps

print(f"100 RPM  = {rpm_to_mps(100, 0.033):.4f} m/s")
print(f"0.5 m/s  = {mps_to_rpm(0.5, 0.033):.1f} RPM")
print(f"TB       = {average([1, 2, 3])}")
print(f"TB rỗng  = {average([])}")
