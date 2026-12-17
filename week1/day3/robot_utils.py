# Module chứa các hàm dùng chung cho robot
import math


def rpm_to_mps(rpm, wheel_radius):
    """Đổi vòng/phút sang m/s."""
    return 0.0  # TODO: chép công thức từ Ngày 2


def mps_to_rpm(v, wheel_radius):
    """Đổi m/s sang vòng/phút."""
    return 0.0  # TODO: v * 60 / (chu vi bánh)


def average(values):
    """Trung bình của list, trả về 0.0 nếu list rỗng."""
    return 0.0  # TODO: kiểm tra list rỗng trước, sau đó sum() / len()
