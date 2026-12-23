# Robot 2 bánh mô phỏng: Nhiệm vụ 1 đến 9

Chín bài tập điều khiển một robot 2 bánh bằng Python. Mỗi bài thêm một khả năng cho robot:

| Nhiệm vụ | Robot làm được gì | Kiến thức chính |
|---|---|---|
| [1. Lái tới cờ](#nhiệm-vụ-1-lái-robot-tới-lá-cờ) | Đi theo đường cong tới một điểm cố định | Cách xe 2 bánh rẽ |
| [2. Phanh trước tường](#nhiệm-vụ-2-phanh-trước-tường) | Tự dừng khi gần vật cản | Đọc cảm biến, quãng đường phanh |
| [3. Tự tìm cờ](#nhiệm-vụ-3-robot-tự-tìm-cờ) | Tới cờ dù cờ ở đâu | Góc, sai số, điều khiển P |
| [4. Đọc hộp đen](#nhiệm-vụ-4-đọc-hộp-đen) | Đánh giá chuyến đi bằng số liệu | NumPy, tính quãng đường |
| [5. Đi tuần](#nhiệm-vụ-5-đi-tuần) | Đi qua nhiều cờ, nhiều vòng | List, máy trạng thái |
| [6. Cảm biến nhiễu](#nhiệm-vụ-6-cảm-biến-nhiễu) | Phanh đúng dù cảm biến báo sai | Lọc nhiễu |
| [7. Né vật cản](#nhiệm-vụ-7-né-vật-cản) | Vòng qua vật cản | Vector |
| [8. Tìm K tốt nhất](#nhiệm-vụ-8-tìm-k-tốt-nhất) | Tự thử và chọn tham số | Thí nghiệm, biểu đồ |
| [9. Giao hàng](#nhiệm-vụ-9-robot-giao-hàng) | Đi nhiều cờ và né vật cản | Ghép mọi thứ |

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

Cần có Python 3, NumPy và Matplotlib (`pip install numpy matplotlib`). Matplotlib chỉ dùng ở Nhiệm vụ 8.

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
| `path=[(x, y), ...]` | Nhiều lá cờ phải đi qua theo thứ tự (Nhiệm vụ 5, 9) |
| `obstacles=[(x, y, r), ...]` | Vật cản tròn bán kính r (Nhiệm vụ 7, 9) |
| `noise=True` | Cảm biến có nhiễu (Nhiệm vụ 6) |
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

## Nhiệm vụ 5: Đi tuần

File: [nv5_di_tuan.py](nv5_di_tuan.py)

### Đề bài

Robot bảo vệ phải đi qua 4 lá cờ **theo đúng thứ tự**, rồi quay lại cờ 1 và đi thêm một vòng nữa. Tổng cộng là 8 lượt cờ.

### Phân tích

Bộ lái ở Nhiệm vụ 3 chỉ biết đi tới **một** điểm. Nếu chỉ dùng nó, robot tới cờ 1 rồi quay vòng mãi ở đó. Nó thiếu hai thứ:
- **Trí nhớ:** mình đang đi tới cờ số mấy?
- **Quy tắc chuyển:** khi nào thì đổi sang cờ kế tiếp?

Ta chia robot thành 2 phần:

| Phần | Nhiệm vụ | Trong code |
|---|---|---|
| Bộ não | Chọn cờ cần tới | `control` và `nho["i"]` |
| Tay lái | Lái tới điểm được giao | `lai_toi`, chính là Nhiệm vụ 3 |

### Cách giải

**Bước 1. Tạo trí nhớ bên ngoài hàm.**

```python
nho = {"i": 0}
```

Biến tạo bên trong `control` mất đi sau mỗi lần gọi. `nho` nằm ngoài nên giữ được giá trị, giống biến `static` trong C.

**Bước 2. Đo khoảng cách tới cờ hiện tại.**

```python
x, y = CO[nho["i"]]
con_lai = math.hypot(x - robot.x, y - robot.y)
```

**Bước 3. Tới gần thì chuyển cờ.**

```python
if con_lai < 0.1 :
    nho["i"] = (nho["i"] + 1) % len(CO)
    x, y = CO[nho["i"]]
```

Dùng `< 0.1` thay vì `== 0`, vì robot gần như không bao giờ đứng đúng tâm cờ từng milimét.

Phép `%` (chia lấy dư) giúp số thứ tự quay về 0 sau cờ cuối:

| `nho["i"]` | Cộng 1 | Chia 4 lấy dư |
|---|---|---|
| 0 | 1 | 1 |
| 1 | 2 | 2 |
| 2 | 3 | 3 |
| 3 | 4 | **0**, quay lại cờ 1 |

**Bước 4. Giao điểm đến cho tay lái.**

```python
return lai_toi(robot, x, y)
```

Kết quả: qua đủ 8 cờ sau **44.5 giây**.

### Hàm và lệnh đã dùng

| Cú pháp | Tác dụng |
|---|---|
| `CO = [(1.2, 0.0), ...]` | List chứa các toạ độ, mỗi toạ độ là một tuple (x, y) |
| `CO[0]` | Phần tử đầu tiên. List đếm từ 0 |
| `x, y = CO[0]` | Tách một tuple thành 2 biến |
| `nho = {"i": 0}`, `nho["i"]` | Dict: lưu giá trị theo tên, đọc lại bằng tên |
| `len(CO)` | Số phần tử của list. Thêm cờ thì code vẫn đúng |
| `(a + 1) % n` | Đếm xoay vòng từ 0 đến n − 1. **Cần ngoặc**, vì `%` được tính trước `+` |
| `math.hypot(a, b)` | √(a² + b²), khoảng cách giữa 2 điểm |
| `path=CO * 2` | List lặp lại 2 lần, để mô phỏng yêu cầu đi 2 vòng |

### Điều rút ra

Robot nhớ mình đang ở bước nào và chuyển bước khi đủ điều kiện. Cách làm này gọi là **máy trạng thái**, dùng ở hầu hết robot thật.

---

## Nhiệm vụ 6: Cảm biến nhiễu

File: [nv6_cam_bien_nhieu.py](nv6_cam_bien_nhieu.py)

### Đề bài

Giống Nhiệm vụ 2, robot phải dừng cách tường 5 đến 15 cm. Nhưng lần này cảm biến không hoàn hảo: số đo dao động nhẹ, và thỉnh thoảng có một số **sai hẳn** (3 cm hoặc 400 cm).

Robot có phanh khẩn cấp: đã phanh là không chạy lại.

### Phân tích

Nếu tin ngay số đo mới nhất, chỉ cần một lần cảm biến báo nhầm 3 cm là robot phanh hẳn, dù tường còn cách vài mét.

Số sai chỉ xuất hiện **lẻ loi**, còn các số xung quanh vẫn đúng. Vậy đừng tin một số, hãy nhìn **5 số gần nhất**.

Ví dụ khi tường còn cách khoảng 200 cm:

```
5 số gần nhất:  201, 200, 3, 200, 199
Số mới nhất có thể là 3        → phanh nhầm
Trung bình = 803 / 5 = 160.6   → chưa phanh, đúng
```

### Cách giải

**Bước 1. Lưu mọi số đo vào list.**

```python
so_do.append(robot.front)
```

**Bước 2. Lấy trung bình 5 số cuối.** Cách này gọi là **trung bình trượt**.

```python
khoang_cach = np.mean(so_do[-5:])
```

**Bước 3. Quyết định dựa trên số đã lọc, và nhớ lại quyết định đó.**

```python
if khoang_cach < 15:
    nho["da_phanh"] = True
speed = 0.0 if nho["da_phanh"] else 0.2
```

### So sánh các cách lọc

Chạy thử mỗi cách 200 lần:

| Cách | Thành công | Dừng cách tường |
|---|---|---|
| Tin số mới nhất | 0/200 | 200 đến 330 cm |
| **Trung bình 5 số** (đang dùng) | **200/200** | 8.0 đến 13.6 cm |
| Trung vị 5 số | 200/200 | 8.8 đến 11.2 cm |

Trung vị là số đứng giữa sau khi sắp xếp. Với ví dụ trên: 3, 199, **200**, 200, 201. Số sai bị đẩy ra rìa nên không ảnh hưởng gì, còn trung bình vẫn bị nó kéo lệch. Vì vậy trung vị dừng ổn định hơn. Muốn thử, đổi `np.mean` thành `np.median`.

Lọc càng nhiều số thì càng mượt nhưng robot phản ứng càng chậm.

### Hàm và lệnh đã dùng

| Cú pháp | Tác dụng |
|---|---|
| `so_do = []` | Tạo list rỗng |
| `so_do.append(x)` | Thêm `x` vào cuối list |
| `so_do[-5:]` | 5 phần tử cuối. List chưa đủ 5 thì lấy hết, không báo lỗi |
| `np.mean(list)` | Trung bình cộng |
| `np.median(list)` | Trung vị |
| `a if điều_kiện else b` | Chọn `a` khi đúng, `b` khi sai. Giống `điều_kiện ? a : b` trong C |
| `noise=True` | Bật chế độ cảm biến nhiễu |

---

## Nhiệm vụ 7: Né vật cản

File: [nv7_ne_vat_can.py](nv7_ne_vat_can.py)

### Đề bài

Giữa robot và lá cờ có một vật cản tròn, bán kính 0.3 m. Tới được cờ mà không va vào nó.

### Phân tích

Tưởng tượng có hai lực tác động lên robot:
- Lá cờ **kéo** robot lại gần.
- Vật cản **đẩy** robot ra xa, càng gần đẩy càng mạnh.

Robot đi theo hướng của **tổng hai lực**. Ở xa chỉ có lực kéo nên robot đi thẳng. Tới gần vật cản, lực đẩy bẻ hướng đi sang bên.

Mỗi lực là một **vector**: một mũi tên có hướng và độ dài, viết bằng mảng NumPy `[x, y]`.

### Cách giải

**Bước 1. Tính lực kéo.**

```python
keo = CO - vi_tri
keo = keo / np.linalg.norm(keo)
```

Lấy điểm đích trừ điểm hiện tại được mũi tên chỉ về cờ. Chia cho độ dài của chính nó để độ dài luôn bằng 1, nếu không thì cờ càng xa kéo càng mạnh.

**Bước 2. Tính lực đẩy.**

```python
ra_xa = vi_tri - VAT_CAN
d = np.linalg.norm(ra_xa)
if d < 0.8:
    day = ra_xa / d * (0.8 - d) * 4
```

Đọc công thức `ra_xa / d * (0.8 - d) * 4` theo từng phần:

| Phần | Ý nghĩa |
|---|---|
| `ra_xa / d` | Hướng đẩy, độ dài bằng 1 |
| `(0.8 - d)` | Độ mạnh: bằng 0 khi cách 0.8 m, tăng dần khi tới gần |
| `* 4` | Hệ số chỉnh lực đẩy |

`d` tính từ **tâm** vật cản.

**Bước 3. Cộng hai lực rồi lái theo hướng đó.**

```python
huong = keo + day
sai_so = wrap(math.atan2(huong[1], huong[0]) - robot.theta)
w = 5.0 * sai_so
```

Từ đây trở đi giống Nhiệm vụ 3, chỉ thay hướng tới cờ bằng hướng của tổng lực.

### Ảnh hưởng của hệ số lực đẩy

| Hệ số | Kết quả |
|---|---|
| 0 (không đẩy) | Va vật cản |
| 2 | Vẫn va, lực đẩy quá yếu |
| 3 | Tới cờ sau 15.9 giây |
| **4** | **Tới cờ sau 17.3 giây** |
| 8 | Tới cờ sau 25.8 giây, đi vòng xa |

### Hàm và lệnh đã dùng

| Cú pháp | Tác dụng |
|---|---|
| `np.array([x, y])` | Tạo vector. Hai vector cộng, trừ được với nhau theo từng phần tử |
| `a - b` | Mũi tên đi từ điểm `b` tới điểm `a` |
| `np.linalg.norm(v)` | Độ dài của vector |
| `v / np.linalg.norm(v)` | Giữ hướng, đưa độ dài về 1 (chuẩn hoá) |
| `np.zeros(2)` | Vector `[0, 0]`: ban đầu chưa có lực đẩy |
| `huong[0]`, `huong[1]` | Thành phần x và y của vector |
| `obstacles=[(x, y, bán_kính)]` | Đặt vật cản vào sân |

### Điều rút ra

Cách này gọi là **trường thế** (potential field). Điểm yếu: nếu vật cản nằm chính xác trên đường thẳng tới cờ, lực kéo và lực đẩy ngược chiều nhau nên robot có thể bị kẹt.

---

## Nhiệm vụ 8: Tìm K tốt nhất

File: [nv8_tim_k.py](nv8_tim_k.py)

### Đề bài

Ở Nhiệm vụ 3 ta đoán `K = 3`. Hãy để máy tính tự thử nhiều giá trị `K`, vẽ biểu đồ và chọn giá trị cho **hiệu quả cao nhất**.

### Phân tích

Thử một lần với một vị trí cờ thì chưa công bằng, vì cờ ở ngay phía trước luôn dễ hơn. Vì vậy mỗi `K` được thử với cờ ở **6 hướng**, rồi lấy trung bình. Hiệu quả tính như Nhiệm vụ 4.

### Cách giải

**Bước 1. Chọn các giá trị `K` trải rộng.**

```python
cac_k = [0.3, 0.5, 1, 2, 3, 5, 10, 20, 30]
```

**Bước 2. Với mỗi `K`, chạy 6 chuyến và lấy trung bình.**

```python
for K in cac_k:
    ket_qua = [hieu_qua(K, goc) for goc in CAC_GOC]
    trung_binh.append(np.mean(ket_qua))
```

Hàm `hieu_qua(K, goc)` cho robot chạy ngầm một chuyến, không mở trình duyệt, rồi trả về hiệu quả. Không tới được cờ thì tính là 0.

**Bước 3. Tìm `K` có kết quả cao nhất.**

```python
k_tot_nhat = cac_k[np.argmax(trung_binh)]
```

`np.argmax` cho biết **vị trí** của số lớn nhất. Dùng vị trí đó để lấy ra `K` tương ứng.

### Kết quả

![Biểu đồ hiệu quả theo K](bieu_do_k.png)

| `K` | 0.3 | 0.5 | 1 | 2 | 3 | **5** | 10 | 20 | 30 |
|---|---|---|---|---|---|---|---|---|---|
| Hiệu quả (%) | 0 | 77 | 84 | 93 | 97 | **99** | 97 | 93 | 89 |

- **`K` quá nhỏ:** robot rẽ chậm, đi vòng rộng. Với 0.3, robot không tới được cờ ở cả 6 hướng.
- **`K` quá lớn:** robot bẻ lái quá gắt, lắc qua lắc lại.
- **`K = 5`** là tốt nhất trong các giá trị đã thử. Đó là lý do Nhiệm vụ 7 và 9 dùng `w = 5.0 * sai_so`.

### Hàm và lệnh đã dùng

| Cú pháp | Tác dụng |
|---|---|
| `[f(x) for x in list]` | Gọi `f` với từng phần tử, gom kết quả thành list mới |
| `math.radians(độ)` | Đổi độ sang radian |
| `simulate(control, goal=co)` | Chạy mô phỏng ngầm, trả về: thành công hay không, thông báo, dữ liệu chuyến đi |
| `ok, _, frames = ...` | Nhận 3 giá trị, `_` là giá trị ta không cần dùng |
| `np.argmax(list)` | Vị trí của phần tử lớn nhất |
| `matplotlib.use("Agg")` | Vẽ thẳng ra file ảnh, không cần mở cửa sổ |
| `plt.plot(x, y, "o-")` | Vẽ đường nối các điểm tròn |
| `plt.xscale("log")` | Trục x theo thang logarit, để nhìn rõ cả số nhỏ lẫn số lớn |
| `plt.xlabel`, `plt.ylabel`, `plt.title` | Đặt tên trục và tiêu đề |
| `plt.savefig(đường_dẫn)` | Lưu biểu đồ thành ảnh |

---

## Nhiệm vụ 9: Robot giao hàng

File: [nv9_giao_hang.py](nv9_giao_hang.py)

### Đề bài

Bài tổng kết: robot đi qua 3 lá cờ theo thứ tự, né 2 vật cản, càng nhanh càng tốt.

### Phân tích

Bài này không cần kiến thức mới, chỉ ghép những gì đã có:

| Câu hỏi | Lấy từ |
|---|---|
| Đang đi tới cờ nào? | Nhiệm vụ 5 |
| Né vật cản về hướng nào? | Nhiệm vụ 7, lặp cho từng vật cản |
| Lái 2 bánh thế nào? | Nhiệm vụ 3, với `K = 5` từ Nhiệm vụ 8 |

### Cách giải

**Bước 1. Chọn cờ và tính lực kéo.**

```python
co = np.array(CO[nho["i"]])
keo = co - vi_tri
con_lai = np.linalg.norm(keo)
if con_lai < 0.1 and nho["i"] < len(CO) - 1:
    nho["i"] += 1
keo = keo / con_lai
```

Ở đây robot chỉ đi 1 lượt, nên dùng điều kiện "chưa phải cờ cuối" thay cho phép `%`.

**Bước 2. Cộng lực đẩy của từng vật cản.**

```python
for x, y, r in VAT_CAN:
    vat_can = np.array([x, y])
    ra_xa = vi_tri - vat_can
    d = np.linalg.norm(ra_xa)
    if d < r + 0.5:
        day = ra_xa / d * (r + 0.5 - d) * 4
        keo += day
```

Hai điểm khác Nhiệm vụ 7:
- **`keo += day`** cộng dồn, để robot chịu lực của **mọi** vật cản.
- **`r + 0.5`** thay cho số `0.8` cố định: robot bắt đầu né khi còn cách **mép** vật cản 0.5 m, dù vật cản to hay nhỏ.

**Bước 3. Lái theo tổng lực.**

```python
sai_so = wrap(math.atan2(huong[1], huong[0]) - robot.theta)
w = 5.0 * sai_so
return 0.25 - w * 0.08, 0.25 + w * 0.08
```

Kết quả: qua đủ 3 cờ sau **36.2 giây**.

### Làm sao để nhanh hơn?

Thời gian khi thay đổi tốc độ và hệ số lực đẩy:

| Tốc độ (m/s) | Lực đẩy 3 | Lực đẩy 4 | Lực đẩy 5 | Lực đẩy 6 |
|---|---|---|---|---|
| **0.25** | 35.8 s | **36.2 s** (hiện tại) | 37.3 s | 40.0 s |
| 0.35 | 26.8 s | 28.0 s | 30.7 s | 32.6 s |
| 0.40 | va | 25.5 s | 27.6 s | 30.3 s |
| 0.45 | va | va | 24.6 s | 25.9 s |

Chạy càng nhanh thì robot rẽ càng kém, nên phải đẩy mạnh hơn để kịp né. Nhưng đẩy quá mạnh thì đường đi dài ra. Tìm điểm cân bằng này là việc thường xuyên khi chỉnh robot thật.

### Hàm và lệnh đã dùng

| Cú pháp | Tác dụng |
|---|---|
| `for x, y, r in VAT_CAN:` | Lặp qua từng vật cản, tách luôn thành 3 biến |
| `điều_kiện_1 and điều_kiện_2` | Chỉ đúng khi cả hai cùng đúng |
| `keo += day` | Cộng thêm vector `day` vào `keo` |
| `np.array(CO[0])` | Đổi tuple thành vector để trừ được với `vi_tri` |

---

## Chín nhiệm vụ nối với nhau thế nào?

| Khả năng của robot | Nhiệm vụ | Tên gọi trong robotics |
|---|---|---|
| Di chuyển | 1 | Động học xe 2 bánh |
| Cảm nhận | 2, 6 | Đọc và lọc cảm biến |
| Tự lái | 3 | Điều khiển vòng kín, bộ điều khiển P |
| Ghi nhớ việc đang làm | 5 | Máy trạng thái |
| Né vật cản | 7 | Trường thế |
| Đánh giá và tinh chỉnh | 4, 8 | Đo lường, tối ưu tham số |
| Ghép tất cả | 9 | Robot tự hành |
