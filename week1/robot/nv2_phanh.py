# NHIỆM VỤ 2: Dừng trước bức tường, cách tường từ 5 đến 15 cm
# Chạy luôn file này: robot sẽ đâm vào tường. Hãy cứu nó.

from sim import run


def control(robot):
    # robot.front là khoảng cách tới tường, tính bằng cm
    speed = 0.2

    # Viết code của bạn ở đây: đổi speed tùy theo robot.front
    if robot.front < 15:
        speed = 0.0

    return speed, speed


run(control, wall_x=2.0, start=(-1.5, 0.0, 0.0), title="Nhiệm vụ 2: Phanh trước tường")
