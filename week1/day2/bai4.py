# Bài 4: Dict cấu hình robot + dùng lại hàm của Bài 1
# Kết quả mong đợi: Bài 4: Vận tốc tối đa = 0.69 m/s

from bai1 import rpm_to_mps  # dùng lại hàm đã viết ở bai1.py

robot = {"wheel_radius": 0.033, "wheel_base": 0.16, "max_rpm": 200}

# Bước 1: in từng cặp key = value
for key, value in robot.items():
    pass  # TODO: print(f"{key} = {value}")

# Bước 2: tính vận tốc tối đa, lấy giá trị từ dict theo dạng robot["tên_key"]
vmax = 0  # TODO: vmax = rpm_to_mps(..., ...)
print(f"Bài 4: Vận tốc tối đa = {vmax:.2f} m/s")
