# NHIỆM VỤ 6: Phanh trước tường, nhưng cảm biến thỉnh thoảng báo sai
# Chạy thử vài lần: robot phanh gấp giữa đường dù tường còn rất xa.

import numpy as np

from sim import run

so_do = []                  # các số đo cảm biến đã nhận
nho = {"da_phanh": False}   # phanh khẩn cấp: đã phanh là không chạy lại


def control(robot):
    so_do.append(robot.front)

    # Dòng này tin ngay số đo mới nhất. Hãy sửa để dùng 5 số đo gần nhất: so_do[-5:]
    khoang_cach = np.mean(so_do[-5:])  # Lấy trung bình của 5 số đo gần nhất

    if khoang_cach < 15:
        nho["da_phanh"] = True
    speed = 0.0 if nho["da_phanh"] else 0.2
    return speed, speed


run(control, wall_x=2.0, start=(-1.5, 0.0, 0.0), noise=True, title="Nhiệm vụ 6: Cảm biến nhiễu")
