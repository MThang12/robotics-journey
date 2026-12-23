# NHIỆM VỤ 9 (tổng kết tuần): Robot giao hàng
# Qua 3 lá cờ theo thứ tự, không va vật cản nào, càng nhanh càng tốt.
# Không có khung sẵn: hãy ghép code bạn đã viết ở Nhiệm vụ 5 và Nhiệm vụ 7.

import math

import numpy as np

from sim import run, wrap

CO = [(1.6, 0.9), (1.6, -0.8), (-1.6, -0.8)]
VAT_CAN = [(0.0, 0.35, 0.25), (0.1, -0.9, 0.25)]   # (x, y, bán kính)
nho = {"i": 0}   # trí nhớ của robot: đang đi tới cờ số mấy (đếm từ 0)

def control(robot):
    vi_tri = np.array([robot.x, robot.y])
    co = np.array(CO[nho["i"]])
    keo = co - vi_tri                    # mũi tên từ robot tới cờ
    con_lai = np.linalg.norm(keo)         # còn cách cờ bao xa (m)
    if con_lai < 0.1 and nho["i"] < len(CO) - 1:
        nho["i"] += 1
    keo = keo / con_lai

    for x, y, r in VAT_CAN:
        vat_can = np.array([x, y])
        ra_xa = vi_tri - vat_can
        d = np.linalg.norm(ra_xa)
        if d < r + 0.5:
            day = ra_xa / d * (r + 0.5 - d) * 4     # càng gần đẩy càng mạnh
            keo += day
    huong = keo
    sai_so = wrap(math.atan2(huong[1], huong[0]) - robot.theta)
    w = 5.0 * sai_so
       
    
    return 0.25 - w * 0.08, 0.25 + w * 0.08


run(control, path=CO, start=(-1.8, 0.0, 0.0), obstacles=VAT_CAN, title="Nhiệm vụ 9: Robot giao hàng")
