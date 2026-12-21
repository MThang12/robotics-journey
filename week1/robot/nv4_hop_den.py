# NHIỆM VỤ 4: Đọc hộp đen của chuyến chạy gần nhất
# Mỗi lần robot chạy, nó ghi lại hop_den.csv. Robot đi có thẳng không, hay lượn vòng phí pin?

from pathlib import Path

import numpy as np

DT = 0.02   # hộp đen ghi mỗi 0.02 giây

data = np.loadtxt(Path(__file__).with_name("hop_den.csv"), delimiter=",", skiprows=1)
x, y, v = data[:, 1], data[:, 2], data[:, 3]   # mỗi cột là một mảng

da_di = np.sum(v * DT)        # Bước 1: tổng của v * DT (dùng np.sum)
nhanh_nhat = np.max(v)   # Bước 2: giá trị lớn nhất của v
duong_thang = np.hypot(x[-1] - x[0], y[-1] - y[0])  # Bước 3: khoảng cách điểm đầu tới điểm cuối: np.hypot(x[-1] - x[0], y[-1] - y[0])

print(f"Quãng đường đã đi: {da_di:.2f} m")
print(f"Tốc độ cao nhất  : {nhanh_nhat:.2f} m/s")
print(f"Đường chim bay   : {duong_thang:.2f} m")
if da_di > 0:
    print(f"Hiệu quả         : {duong_thang / da_di * 100:.0f} %")
