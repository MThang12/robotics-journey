# Ngày 2: Bài tập Python cơ bản

## Cấu trúc thư mục

```
week1/day2/
├── README.md     ← file này: đề bài và hướng giải
├── bai1.py       ← Đổi RPM sang m/s
├── bai2.py       ← Tính trung bình số đo cảm biến
├── bai3.py       ← Phát hiện và lọc nhiễu
├── bai4.py       ← Dict cấu hình robot
└── bai_them.py   ← Phân loại khoảng cách (bài thêm)
```

### Tạo file bằng terminal
```bash
cd ~/robotics-journey/week1
mkdir -p day2 && cd day2
touch bai1.py bai2.py bai3.py bai4.py bai_them.py
code bai1.py
```

### Tạo file bằng VS Code
Chuột phải vào thư mục `week1`, chọn **New File...**, gõ `day2/bai1.py`. VS Code tự tạo cả thư mục lẫn file.

### Quy tắc đặt tên file
- Chỉ dùng chữ thường không dấu, chữ số và `_`. Ví dụ: `bai_them.py`.
- Không bắt đầu bằng chữ số (`1bai.py` sẽ không `import` được).
- Không đặt trùng tên thư viện có sẵn (`math.py`, `random.py`).

### Chạy một bài
```bash
cd ~/robotics-journey/week1/day2
python bai1.py
```

---

## Bài 1: Đổi tốc độ quay của bánh sang vận tốc dài (`bai1.py`)

**Đề bài:** viết hàm `rpm_to_mps(rpm, wheel_radius)` đổi tốc độ quay của bánh (vòng/phút) sang vận tốc xe (m/s). `wheel_radius` là bán kính bánh, tính bằng mét. In kết quả khi `rpm = 100`, `wheel_radius = 0.033` với 4 chữ số thập phân.

**Hướng giải**
1. Bánh quay 1 vòng thì xe đi được đúng chu vi bánh = 2πr.
2. Trong 1 phút xe đi được `rpm × 2πr` mét. Chia cho 60 để ra m/s.
3. Công thức: **v = rpm × 2πr / 60**.
4. Bọc phần chạy thử trong `if __name__ == "__main__":` để file khác import hàm này mà không bị in thừa.

**Khung code**
```python
import math


def rpm_to_mps(rpm, wheel_radius):
    circumference = ...   # TODO: chu vi bánh = 2 * pi * r
    return ...            # TODO: rpm * chu vi / 60


if __name__ == "__main__":
    print(f"Bài 1: {rpm_to_mps(100, 0.033):.4f} m/s")
```

**Kết quả mong đợi:** `Bài 1: 0.3456 m/s`
**Tự kiểm tra:** `rpm = 0` thì ra 0; rpm tăng gấp đôi thì vận tốc tăng gấp đôi.

---

## Bài 2: Tính trung bình số đo cảm biến (`bai2.py`)

**Đề bài:** cảm biến siêu âm trả về `readings = [12.1, 12.4, 11.9, 30.5, 12.2]` (cm). Tính giá trị trung bình theo 2 cách:
(a) dùng vòng lặp `for` cộng dồn; (b) dùng `sum()` và `len()`.

**Hướng giải**
1. Trung bình = tổng ÷ số phần tử.
2. Cách (a): đặt `total = 0` **trước** vòng lặp, cộng dồn từng phần tử, sau vòng lặp chia cho `len(readings)`.
3. Cách (b): viết gọn trong 1 dòng `sum(readings) / len(readings)`.
4. Lỗi hay gặp: đặt `total = 0` bên trong vòng lặp, khiến biến bị reset ở mỗi lần lặp.

**Khung code**
```python
readings = [12.1, 12.4, 11.9, 30.5, 12.2]

# (a)
total = 0
for r in readings:
    ...   # TODO: cộng dồn r vào total
print("Bài 2a:", ...)   # TODO: total chia cho số phần tử

# (b)
print("Bài 2b:", ...)   # TODO: sum() / len()
```

**Kết quả mong đợi:** cả 2 cách đều ra `15.82`.
**Nhận xét:** chỉ một giá trị nhiễu (30.5) đã kéo trung bình từ khoảng 12 lên gần 16. Bài 3 sẽ xử lý chuyện này.

---

## Bài 3: Phát hiện và loại bỏ nhiễu (`bai3.py`)

**Đề bài:** coi mọi giá trị lớn hơn 20 cm là nhiễu.
1. In vị trí và giá trị của từng điểm nhiễu theo dạng `Nhiễu tại vị trí 3: 30.5`.
2. Tính trung bình của các giá trị còn lại, in với 2 chữ số thập phân.

**Hướng giải**
1. Cần cả vị trí lẫn giá trị nên dùng `for i, r in enumerate(readings):`.
2. Lọc: tạo `clean = []`, giá trị nào `<= THRESHOLD` thì `append` vào.
3. Tính trung bình của `clean`, dùng lại cách (b) của Bài 2.
4. Đặt ngưỡng thành hằng số `THRESHOLD = 20` ở đầu file, không viết thẳng số 20 vào giữa code.
5. Nếu `clean` rỗng thì chia cho 0 sẽ lỗi; kiểm tra `if len(clean) > 0:` trước khi chia.

**Khung code**
```python
THRESHOLD = 20
readings = [12.1, 12.4, 11.9, 30.5, 12.2]

# Bước 1: in vị trí và giá trị nhiễu
for i, r in enumerate(readings):
    if ...:              # TODO: điều kiện là nhiễu
        print(f"Nhiễu tại vị trí {...}: {...}")

# Bước 2: lọc
clean = []
for r in readings:
    if ...:              # TODO: điều kiện hợp lệ
        clean.append(...)

# Bước 3: trung bình sau khi lọc
if len(clean) > 0:
    avg = ...            # TODO
    print(f"Bài 3: TB sau lọc = {avg:.2f}")
else:
    print("Bài 3: không còn dữ liệu hợp lệ")
```

**Kết quả mong đợi**
```
Nhiễu tại vị trí 3: 30.5
Bài 3: TB sau lọc = 12.15
```

---

## Bài 4: Dict cấu hình robot (`bai4.py`)

**Đề bài:** cho
`robot = {"wheel_radius": 0.033, "wheel_base": 0.16, "max_rpm": 200}`
1. In toàn bộ thông số theo dạng `key = value`.
2. Dùng lại hàm `rpm_to_mps` của Bài 1 để tính vận tốc tối đa, in với 2 chữ số thập phân.

**Hướng giải**
1. Duyệt cặp key–value bằng `for key, value in robot.items():`.
2. Lấy giá trị theo key: `robot["max_rpm"]`, `robot["wheel_radius"]`.
3. Không viết lại hàm mà import từ file Bài 1: `from bai1 import rpm_to_mps`. Hai file phải nằm cùng thư mục.
4. Nếu chạy Bài 4 mà thấy in thừa kết quả của Bài 1, hãy kiểm tra lại `if __name__ == "__main__":` trong `bai1.py`.

**Khung code**
```python
from bai1 import rpm_to_mps

robot = {"wheel_radius": 0.033, "wheel_base": 0.16, "max_rpm": 200}

# Bước 1
for key, value in robot.items():
    print(f"{...} = {...}")   # TODO

# Bước 2
vmax = rpm_to_mps(..., ...)   # TODO: lấy giá trị từ dict
print(f"Bài 4: Vận tốc tối đa = {vmax:.2f} m/s")
```

**Kết quả mong đợi**
```
wheel_radius = 0.033
wheel_base = 0.16
max_rpm = 200
Bài 4: Vận tốc tối đa = 0.69 m/s
```

---

## Bài thêm: Phân loại khoảng cách (`bai_them.py`)

**Đề bài:** viết hàm `classify(distance)`:
- `< 10` cm: trả về `"STOP"`
- `< 30` cm: trả về `"SLOW"`
- còn lại: trả về `"GO"`

Chạy thử với `[5, 15, 25, 35]`.

**Hướng giải**
1. Dùng `if / elif / else`. Kiểm tra điều kiện hẹp và nguy hiểm nhất (`< 10`) **trước**. Nếu kiểm tra `< 30` trước thì 5 cm sẽ bị trả về `"SLOW"`.
2. Hàm chỉ `return` kết quả, không tự `print`. Nơi gọi hàm quyết định dùng kết quả thế nào.

**Khung code**
```python
def classify(distance):
    if ...:          # TODO
        return "STOP"
    elif ...:        # TODO
        return "SLOW"
    else:
        return ...   # TODO


for r in [5, 15, 25, 35]:
    print(f"{r:>4} cm → {classify(r)}")
```

**Kết quả mong đợi**
```
   5 cm → STOP
  15 cm → SLOW
  25 cm → SLOW
  35 cm → GO
```

---

## Thứ tự làm và commit
1. Bài 1 (cần xong trước Bài 4), Bài 2, Bài 3, Bài 4, Bài thêm.
2. Sau mỗi bài, chạy `python baiX.py` và so sánh với kết quả mong đợi.
3. Cuối buổi:
```bash
cd ~/robotics-journey && git add . && git commit -m "Day 2: exercises" && git push
```
