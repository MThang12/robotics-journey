# Robot 2 bánh mô phỏng: Nhiệm vụ 1 đến 4

Bốn bài tập điều khiển một robot 2 bánh bằng Python. Mỗi bài thêm một khả năng cho robot:

| Nhiệm vụ | Robot làm được gì | Kiến thức chính |
|---|---|---|
| [1. Lái tới cờ](#nhiệm-vụ-1-lái-robot-tới-lá-cờ) | Đi theo đường cong tới một điểm cố định | Cách xe 2 bánh rẽ |
| [2. Phanh trước tường](#nhiệm-vụ-2-phanh-trước-tường) | Tự dừng khi gần vật cản | Đọc cảm biến, quãng đường phanh |
| [3. Tự tìm cờ](#nhiệm-vụ-3-robot-tự-tìm-cờ) | Tới cờ dù cờ ở đâu | Góc, sai số, điều khiển P |
| [4. Đọc hộp đen](#nhiệm-vụ-4-đọc-hộp-đen) | Đánh giá chuyến đi bằng số liệu | NumPy, tính quãng đường |

## Cách chạy

```bash
cd ~/robotics-journey
source .venv/bin/activate
cd week1/robot
python nv1_toi_co.py
```

| Lệnh | Tác dụng |
|---|---|
| `cd thư_mục` | Chuyển vào thư mục |
| `source .venv/bin/activate` | Bật môi trường Python của dự án, nơi đã cài NumPy |
| `python tên_file.py` | Chạy chương trình, trình duyệt mở ra cho xem robot chạy |

Cần có Python 3 và NumPy (`pip install numpy`).

## Những phần dùng chung

File `sim.py` là bộ mô phỏng: tính chuyển động của robot và vẽ lên trình duyệt. Các bài tập chỉ dùng nó, không cần sửa.

### Robot hoạt động thế nào?

Cứ mỗi 0.02 giây (50 lần mỗi giây), bộ mô phỏng gọi hàm `control` một lần:

```
đọc cảm biến → control(robot) tính tốc độ 2 bánh → robot di chuyển một chút → lặp lại
```

Vòng lặp này giống `loop()` trên Arduino.

### `control(robot)`: hàm bạn viết

Nhận vào trạng thái của robot, trả về **2 số**: tốc độ bánh trái và bánh phải, đơn vị m/s.

| Biến | Ý nghĩa | Đơn vị |
|---|---|---|
| `robot.x`, `robot.y` | Vị trí của robot trên sân | m |
| `robot.theta` | Hướng robot đang quay mặt. 0 là sang phải, số dương là quay sang trái | radian |
| `robot.front` | Khoảng cách tới tường phía trước | cm |

### `run(...)`: hàm chạy mô phỏng

| Tham số | Ý nghĩa |
|---|---|
| `control` | Hàm điều khiển của bạn. Viết `control`, không viết `control()`, vì ta đưa cả hàm cho bộ mô phỏng tự gọi |
| `goal=(x, y)` | Vị trí lá cờ. Tới gần dưới 0.15 m là đạt |
| `wall_x=2.0` | Đặt bức tường tại x = 2.0 m |
| `start=(x, y, theta)` | Vị trí và hướng lúc xuất phát, mặc định là (0, 0, 0) |
| `title="..."` | Tiêu đề hiện trên trang |

### Giới hạn của robot

- Tốc độ mỗi bánh tối đa 0.5 m/s.
- Bánh xe không đổi tốc độ tức thì được: mỗi giây chỉ tăng hoặc giảm 0.5 m/s.
- Khoảng cách 2 bánh là 0.16 m.

---

## Nhiệm vụ 1: Lái robot tới lá cờ

File: [nv1_toi_co.py](nv1_toi_co.py)

### Đề bài

Robot xuất phát ở (0, 0), quay mặt sang phải. Lá cờ ở (1.5, 1.0), tức là phía trước và lệch sang trái. Chọn **một cặp tốc độ cố định** cho 2 bánh để robot tới được cờ.

### Phân tích

Robot không có vô lăng. Nó rẽ nhờ **chênh lệch tốc độ** giữa 2 bánh:

| Tốc độ bánh | Robot sẽ |
|---|---|
| Trái = phải | Đi thẳng |
| Trái < phải | Rẽ trái |
| Trái > phải | Rẽ phải |
| Ngược chiều nhau | Xoay tại chỗ |

Lý do: bánh nhanh hơn đi được quãng đường dài hơn, nên đẩy robot quay về phía bánh chậm.

Cờ nằm bên trái, vậy bánh trái phải chậm hơn bánh phải.

### Cách giải

**Bước 1. Giữ cố định một bánh.** Đặt `BANH_PHAI = 0.4` và chỉ thay đổi `BANH_TRAI`. Đổi một thứ mỗi lần thì mới biết nó ảnh hưởng ra sao.

**Bước 2. Thử và thu hẹp dần.**

| `BANH_TRAI` | Kết quả |
|---|---|
| 0.40 | Đi thẳng, ra khỏi sân |
| 0.30 | Rẽ quá gắt, chạy vòng tròn mãi |
| 0.38 | Rẽ quá ít, trượt cờ |
| **0.36** | **Tới cờ sau 5.2 giây** |

**Bước 3. Kiểm tra bằng công thức.** Khi tốc độ 2 bánh không đổi, robot chạy theo một cung tròn có bán kính:

```
R = (L / 2) × (phải + trái) / (phải − trái)
  = 0.08 × (0.40 + 0.36) / (0.40 − 0.36)
  = 1.52 m
```

Cung tròn đi đúng qua tâm cờ có bán kính khoảng 1.63 m. Hai số gần nhau, nên robot vào được vùng 0.15 m quanh cờ.

### Lời giải

```python
BANH_TRAI = 0.36   # m/s, tối đa 0.5
BANH_PHAI = 0.4   # m/s, tối đa 0.5


def control(robot):
    return BANH_TRAI, BANH_PHAI
```

### Hàm và lệnh đã dùng

| Cú pháp | Tác dụng |
|---|---|
| `from sim import run` | Lấy hàm `run` từ file `sim.py` để dùng |
| `BANH_TRAI = 0.36` | Tạo biến. Tên viết hoa là quy ước cho giá trị không đổi khi chạy |
| `def control(robot):` | Định nghĩa một hàm nhận vào `robot` |
| `return a, b` | Trả về 2 giá trị cùng lúc |
| `run(control, goal=(1.5, 1.0), ...)` | Chạy mô phỏng với lá cờ ở (1.5, 1.0) |

### Điều rút ra

Cặp số này chỉ đúng cho **một** vị trí cờ. Dời cờ đi là phải dò lại từ đầu. Nhiệm vụ 3 giải quyết việc đó.

---

## Nhiệm vụ 2: Phanh trước tường

File: [nv2_phanh.py](nv2_phanh.py)

### Đề bài

Robot chạy thẳng về phía bức tường. Dùng cảm biến khoảng cách `robot.front` để robot dừng lại **cách tường từ 5 đến 15 cm**, không được đâm vào tường.

### Phân tích

Robot có quán tính nên không dừng ngay được. Quãng đường phanh tính theo công thức:

```
quãng đường phanh = v² / (2 × a)      với a = 0.5 m/s²
```

| Tốc độ `v` | Quãng đường phanh |
|---|---|
| 0.4 m/s | 0.16 / 1 = 0.16 m = **16 cm** |
| 0.2 m/s | 0.04 / 1 = 0.04 m = **4 cm** |

Tốc độ giảm một nửa thì quãng đường phanh chỉ còn một phần tư. Chạy 0.4 m/s mà chờ tới lúc còn 15 cm mới phanh thì vẫn đâm tường, vì cần tới 16 cm.

### Cách giải

**Bước 1. Chọn tốc độ dễ phanh.** Với 0.2 m/s, robot chỉ cần 4 cm để dừng.

**Bước 2. Chọn lúc bắt đầu phanh.** Phanh khi còn 15 cm thì robot dừng cách tường khoảng 15 − 4 = 11 cm, nằm giữa khoảng 5 đến 15 cm.

**Bước 3. Viết thành điều kiện.** Hàm `control` được gọi 50 lần mỗi giây, nên mỗi lần chỉ cần hỏi: "còn dưới 15 cm chưa?"

### Lời giải

```python
def control(robot):
    speed = 0.2

    if robot.front < 15:
        speed = 0.0

    return speed, speed
```

Kết quả: dừng cách tường **11.2 cm**, đúng như tính toán.

### Hàm và lệnh đã dùng

| Cú pháp | Tác dụng |
|---|---|
| `speed = 0.2` | Đặt tốc độ mặc định trước, sau đó mới sửa nếu cần |
| `robot.front` | Đọc số đo mới nhất của cảm biến, đơn vị cm |
| `if điều_kiện:` | Chỉ chạy khối lệnh thụt vào bên dưới khi điều kiện đúng |
| `return speed, speed` | Hai bánh cùng tốc độ để robot đi thẳng |
| `wall_x=2.0` | Đặt tường tại x = 2.0 m |
| `start=(-1.5, 0.0, 0.0)` | Cho robot xuất phát xa tường hơn |

### Cách khác: nhanh hơn nhờ 3 vùng

Chạy nhanh khi còn xa, giảm tốc khi tới gần, rồi mới dừng:

```python
    speed = 0.4
    if robot.front < 10:
        speed = 0
    elif robot.front < 30:
        speed = 0.1
```

| Cách | Khoảng cách dừng | Thời gian |
|---|---|---|
| Chạy chậm 0.2 m/s | 11.2 cm | 17.8 giây |
| Chia 3 vùng | 9.0 cm | 10.5 giây |

`elif` chỉ được xét khi `if` phía trên sai. Phải kiểm tra `< 10` trước: nếu kiểm tra `< 30` trước thì ở 5 cm robot vẫn chạy 0.1 m/s và đâm vào tường.

---

## Nhiệm vụ 3: Robot tự tìm cờ

File: [nv3_tu_tim_co.py](nv3_tu_tim_co.py)

### Đề bài

Mỗi lần chạy, lá cờ xuất hiện ở một vị trí **ngẫu nhiên** cách robot 1.4 m. Viết bộ lái để robot luôn tới được cờ, dù cờ ở phía trước, bên cạnh hay sau lưng.

### Phân tích

Không thể chọn sẵn tốc độ như Nhiệm vụ 1. Robot phải tự chỉnh lái liên tục, mỗi lần trả lời 3 câu hỏi:

```
Cờ ở hướng nào?  →  Mình lệch bao nhiêu?  →  Cần xoay nhanh cỡ nào?
   huong_co              sai_so                     w
```

### Cách giải

**Bước 1. Tính hướng tới cờ.**

```python
dx = CO_X - robot.x
dy = CO_Y - robot.y
huong_co = math.atan2(dy, dx)
```

`dx`, `dy` cho biết cờ cách robot bao xa theo mỗi chiều. `atan2` đổi chúng thành góc. Ví dụ robot ở (0, 0), cờ ở (1, 1): góc là 45°, tức 0.785 radian.

**Bước 2. Tính sai số góc.**

```python
sai_so = wrap(huong_co - robot.theta)
```

Lấy hướng **cần đi** trừ hướng **đang đi**. Số dương nghĩa là cờ ở bên trái, số âm là bên phải.

Hàm `wrap` đưa góc về khoảng −180° đến 180° để robot xoay theo đường ngắn. Không có nó, robot có thể xoay trái 340° thay vì xoay phải 20°.

**Bước 3. Tính tốc độ xoay.**

```python
w = K * sai_so
```

Lệch nhiều thì xoay nhanh, lệch ít thì xoay chậm, hết lệch thì đi thẳng. Đây là **bộ điều khiển P** (tỉ lệ), chữ P trong PID.

**Bước 4. Đổi thành tốc độ 2 bánh.**

```python
return V - w * L / 2, V + w * L / 2
```

Cả hai bánh cùng có tốc độ tiến `V`. Muốn xoay trái (`w` dương) thì bớt ở bánh trái và thêm vào bánh phải, đúng quy tắc của Nhiệm vụ 1.

### Ảnh hưởng của `K`

Chạy thử với cờ ở 36 hướng khác nhau, `V = 0.3`:

| `K` | Tới cờ | Hiệu quả trung bình | Robot lái |
|---|---|---|---|
| 0.3 | 4/36 | | Quá lười, đi vòng quanh cờ |
| 0.5 | 36/36 | 76% | Chậm, vòng rộng |
| **3** | **36/36** | **97%** | **Dứt khoát, gần như thẳng** |
| 30 | 36/36 | 89% | Quá gắt, lắc qua lắc lại |

Hiệu quả là đường chim bay chia cho quãng đường thật, cách tính nằm ở Nhiệm vụ 4.

Tăng `V` lên 0.5 thì robot tới nhanh hơn, nhưng hiệu quả với `K = 3` giảm còn 88%. Lý do: bánh xe đã chạy hết mức 0.5 m/s, bánh ngoài không nhanh thêm được nên robot rẽ kém hơn.

### Hàm và lệnh đã dùng

| Cú pháp | Tác dụng |
|---|---|
| `import math` | Nạp thư viện toán có sẵn của Python |
| `import random` | Nạp thư viện tạo số ngẫu nhiên |
| `random.uniform(a, b)` | Một số thực ngẫu nhiên từ a đến b. Ở đây là góc từ −π đến π |
| `math.pi` | Số π |
| `math.cos(goc)`, `math.sin(goc)` | Đổi góc thành toạ độ x, y. Nhân 1.4 để cờ luôn cách 1.4 m |
| `math.atan2(dy, dx)` | Góc của mũi tên (dx, dy). **`dy` đứng trước.** Đúng cho cả 4 phía, kể cả khi `dx = 0` |
| `wrap(goc)` | Đưa góc về khoảng −π đến π. Hàm này nằm trong `sim.py` |

---

## Nhiệm vụ 4: Đọc hộp đen

File: [nv4_hop_den.py](nv4_hop_den.py)

### Đề bài

Mỗi chuyến chạy, robot ghi lại file `hop_den.csv`. Từ file đó, tính:
1. Quãng đường robot đã đi
2. Tốc độ cao nhất
3. Khoảng cách đường chim bay từ điểm đầu tới điểm cuối
4. Hiệu quả của chuyến đi

**Phải chạy một trong các Nhiệm vụ 1 đến 3 trước**, vì file này luôn chứa chuyến gần nhất và không được đưa lên GitHub.

### Dữ liệu

Mỗi dòng cách nhau 0.02 giây:

```
t,x,y,v
0.00,0.0000,0.0000,0.0000
...
5.22,1.5126,0.8509,0.3800
```

Dòng cuối nghĩa là: ở giây 5.22, robot ở (1.51, 0.85) và đang chạy 0.38 m/s.

### Cách giải

**Bước 1. Đọc file và tách cột.**

```python
data = np.loadtxt(Path(__file__).with_name("hop_den.csv"), delimiter=",", skiprows=1)
x, y, v = data[:, 1], data[:, 2], data[:, 3]
```

`data` là bảng số. `data[:, 1]` nghĩa là "mọi hàng, cột 1". Cột đếm từ 0 nên cột 0 là thời gian, cột 1 là x.

**Bước 2. Tính quãng đường.**

```python
da_di = np.sum(v * DT)
```

Tốc độ thay đổi liên tục nên không thể nhân một lần cho cả chuyến. Ta chia thành từng đoạn 0.02 giây, trong đó tốc độ gần như không đổi, tính `v × DT` cho mỗi đoạn rồi cộng lại. Đây là cách tính tích phân bằng máy tính, và cũng là nguyên lý của odometry trên xe thật.

**Bước 3. Tìm tốc độ cao nhất.**

```python
nhanh_nhat = np.max(v)
```

**Bước 4. Tính đường chim bay** bằng định lý Pythagoras.

```python
duong_thang = np.hypot(x[-1] - x[0], y[-1] - y[0])
```

**Bước 5. Tính hiệu quả.** Lấy đường chim bay chia cho quãng đường thật. Càng gần 100% thì robot đi càng thẳng. Điều kiện `if da_di > 0` tránh lỗi chia cho 0 khi robot không di chuyển.

### Ví dụ: hộp đen của Nhiệm vụ 1

```
Quãng đường đã đi: 1.84 m
Tốc độ cao nhất  : 0.38 m/s
Đường chim bay   : 1.74 m
Hiệu quả         : 94 %
```

Kiểm tra lại bằng tay:
- Đường chim bay: √(1.5126² + 0.8509²) ≈ 1.74 m.
- Tốc độ: trung bình 2 bánh, (0.36 + 0.40) / 2 = 0.38 m/s.
- Robot đi dư 10 cm vì nó chạy theo đường cong.

### Hàm và lệnh đã dùng

| Cú pháp | Tác dụng |
|---|---|
| `import numpy as np` | Nạp NumPy, gọi tắt là `np` |
| `Path(__file__).with_name("hop_den.csv")` | Đường dẫn tới file nằm cạnh file code này, chạy từ thư mục nào cũng đúng |
| `np.loadtxt(file, delimiter=",", skiprows=1)` | Đọc file CSV thành bảng số, cột cách nhau bằng dấu phẩy, bỏ qua 1 dòng tiêu đề |
| `data[:, 1]` | Lấy cả cột 1 |
| `v * DT` | Nhân từng phần tử của mảng với `DT`, không cần vòng lặp |
| `np.sum(mảng)` | Cộng tất cả phần tử |
| `np.max(mảng)` | Phần tử lớn nhất |
| `x[0]`, `x[-1]` | Phần tử đầu và phần tử cuối |
| `np.hypot(a, b)` | Tính √(a² + b²), ví dụ `np.hypot(3, 4)` ra `5.0` |
| `print(f"{da_di:.2f} m")` | In số với 2 chữ số thập phân |

---

## Bốn nhiệm vụ nối với nhau thế nào?

- **Nhiệm vụ 1** cho biết 2 bánh tạo ra chuyển động ra sao.
- **Nhiệm vụ 2** cho robot biết phản ứng với cảm biến.
- **Nhiệm vụ 3** ghép hai điều đó: đo sai số rồi tự chỉnh bánh xe, lặp lại liên tục. Cách làm này gọi là **điều khiển vòng kín**.
- **Nhiệm vụ 4** đo xem bộ điều khiển tốt tới đâu, để chỉnh `K` bằng số liệu thay vì cảm tính.
