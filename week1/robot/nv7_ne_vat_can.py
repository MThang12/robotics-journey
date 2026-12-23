# NHIỆM VỤ 7: Tới cờ mà không va vật cản
# Ý tưởng: cờ KÉO robot lại gần, vật cản ĐẨY robot ra xa. Robot đi theo tổng hai lực.

import math

import numpy as np

from sim import run, wrap

CO = np.array([1.8, 0.0])
VAT_CAN = np.array([0.3, 0.05])
BAN_KINH = 0.3


def control(robot):
    vi_tri = np.array([robot.x, robot.y])

    keo = CO - vi_tri                    # mũi tên từ robot tới cờ
    keo = keo / np.linalg.norm(keo)      # giữ hướng, đưa độ dài về 1

    day = np.zeros(2)                    # chưa có lực đẩy nên robot đâm thẳng vào vật cản
    # Viết code của bạn ở đây:
    #   1. ra_xa = mũi tên từ vật cản tới robot
    #   2. d = độ dài của ra_xa
    #   3. nếu d < 0.8: day = ra_xa / d * (0.8 - d) * 4     (càng gần đẩy càng mạnh)
    ra_xa = vi_tri - VAT_CAN
    d = np.linalg.norm(ra_xa)
    if d < 0.8:
        day = ra_xa / d * (0.8 - d) * 4

    huong = keo + day
    sai_so = wrap(math.atan2(huong[1], huong[0]) - robot.theta)
    w = 5.0 * sai_so
    return 0.25 - w * 0.08, 0.25 + w * 0.08


run(control, goal=(1.8, 0.0), start=(-1.8, 0.0, 0.0), obstacles=[(0.3, 0.05, BAN_KINH)],
    title="Nhiệm vụ 7: Né vật cản")
