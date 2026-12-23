# NHIỆM VỤ 8: Tìm K tốt nhất bằng biểu đồ, thay vì thử từng số bằng tay
# Kết quả là ảnh bieu_do_k.png nằm cạnh file này, mở bằng VS Code để xem.

import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")   # vẽ thẳng ra file ảnh
import matplotlib.pyplot as plt
import numpy as np

from sim import DT, simulate, wrap

CAC_GOC = [-150, -90, -30, 30, 90, 150]   # thử cờ ở 6 hướng (độ)


def hieu_qua(K, goc):
    """Cho robot chạy ngầm một chuyến với K, trả về hiệu quả (%). Không tới được cờ thì là 0."""
    co = (1.4 * math.cos(math.radians(goc)), 1.4 * math.sin(math.radians(goc)))

    def control(robot):
        w = K * wrap(math.atan2(co[1] - robot.y, co[0] - robot.x) - robot.theta)
        return 0.3 - w * 0.08, 0.3 + w * 0.08

    ok, _, frames = simulate(control, goal=co)
    if not ok:
        return 0.0
    f = np.array(frames)
    da_di = np.sum((f[:, 4] + f[:, 5]) / 2 * DT)
    return np.hypot(f[-1, 1], f[-1, 2]) / da_di * 100


cac_k = [0.3, 0.5, 1, 2, 3, 5, 10, 20, 30]   # Bước 1: thêm nhiều giá trị nữa, tới khoảng 30

trung_binh = []
for K in cac_k:
    ket_qua = [hieu_qua(K, goc) for goc in CAC_GOC]
    trung_binh.append(np.mean(ket_qua))   # Bước 2: thay 0.0 bằng trung bình của ket_qua (np.mean)
    print(f"K = {K:>4}: {trung_binh[-1]:.0f} %")

# Bước 3: tìm K tốt nhất. Gợi ý: np.argmax(trung_binh) cho vị trí của số lớn nhất
k_tot_nhat = cac_k[np.argmax(trung_binh)]
print("K tốt nhất:", k_tot_nhat)

plt.plot(cac_k, trung_binh, "o-")
plt.xscale("log")
plt.xlabel("K")
plt.ylabel("Hiệu quả trung bình (%)")
plt.title("Chọn K cho bộ lái")
plt.grid(True)
plt.savefig(Path(__file__).with_name("bieu_do_k.png"), dpi=120)
print("Đã lưu bieu_do_k.png")
