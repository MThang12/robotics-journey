# NHIỆM VỤ 1: Lái robot tới lá cờ
# Chạy luôn file này để xem chuyện gì xảy ra, rồi đổi 2 con số bên dưới.

from sim import run

BANH_TRAI = 0.36   # m/s, tối đa 0.5
BANH_PHAI = 0.4   # m/s, tối đa 0.5


def control(robot):
    return BANH_TRAI, BANH_PHAI


run(control, goal=(1.5, 1.0), title="Nhiệm vụ 1: Lái robot tới lá cờ")
