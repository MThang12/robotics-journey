# NHIỆM VỤ 5: Robot bảo vệ đi tuần qua 4 lá cờ theo thứ tự
# Chạy thử: robot tới cờ 1 rồi cứ quay vòng ở đó, vì nó không biết phải đi tiếp.

import math

from sim import run, wrap

CO = [(1.2, 0.0), (1.2, 1.2), (-1.2, 1.2), (-1.2, 0.0)]
nho = {"i": 0}   # trí nhớ của robot: đang đi tới cờ số mấy (đếm từ 0)


def lai_toi(robot, x, y):
    """Bộ lái của bạn ở Nhiệm vụ 3."""
    sai_so = wrap(math.atan2(y - robot.y, x - robot.x) - robot.theta)
    w = 3.0 * sai_so
    return 0.3 - w * 0.08, 0.3 + w * 0.08


def control(robot):
    x, y = CO[nho["i"]]
    con_lai = math.hypot(x - robot.x, y - robot.y)   # còn cách cờ bao xa (m)

    if con_lai < 0.1 :
        nho["i"] = (nho["i"] + 1) % len(CO)   # đi tới cờ tiếp theo
        x, y = CO[nho["i"]]

    return lai_toi(robot, x, y)


run(control, path=CO * 2, title="Nhiệm vụ 5: Đi tuần")
