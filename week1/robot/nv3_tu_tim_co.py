# NHIỆM VỤ 3: Robot tự tìm lá cờ, dù cờ nằm ở đâu
# Mỗi lần chạy, cờ ở một chỗ khác, nên không thể chỉnh số bằng tay như Nhiệm vụ 1.

import math
import random

from sim import run, wrap

K = 3.0      # độ "gắt" khi bẻ lái
V = 0.3      # tốc độ tiến (m/s)
L = 0.16     # khoảng cách 2 bánh (m)

goc = random.uniform(-math.pi, math.pi)
CO_X = 1.4 * math.cos(goc)
CO_Y = 1.4 * math.sin(goc)


def control(robot):
    dx = CO_X - robot.x
    dy = CO_Y - robot.y
    huong_co = math.atan2(dy, dx)
    sai_so = wrap(huong_co - robot.theta)
    w = K * sai_so

    return V - w * L / 2, V + w * L / 2


run(control, goal=(CO_X, CO_Y), title="Nhiệm vụ 3: Robot tự tìm cờ")
