# Ngày 3: Module, file CSV và xử lý lỗi (khoảng 2 giờ)

**Mục tiêu:** tách code thành module dùng lại được, ghi và đọc dữ liệu cảm biến ra file CSV, và viết chương trình không bị dừng khi gặp dữ liệu lỗi.

| Thời gian | Nội dung |
|---|---|
| 65 phút | Đọc và gõ thử 4 khái niệm |
| 50 phút | Làm 4 bài tập |
| 5 phút | Commit và push |

```
week1/day3/
├── README.md       ← file này
├── robot_utils.py  ← Bài 1: module chứa các hàm dùng chung
├── bai1.py         ← Bài 1: chạy thử module
├── bai2.py         ← Bài 2: ghi file CSV
├── bai3.py         ← Bài 3: đọc và lọc CSV
└── bai4.py         ← Bài 4: xử lý lỗi
```

**Luôn chạy từ đúng thư mục này**, vì `temp.csv` được tạo ở thư mục bạn đang đứng:

```bash
cd ~/robotics-journey && source .venv/bin/activate
cd week1/day3
python bai1.py
```

Nút ▶ của VS Code thường chạy từ thư mục gốc `robotics-journey`, khi đó `temp.csv` sẽ nằm sai chỗ. Hôm nay hãy chạy bằng lệnh trong terminal.

---

## Phần A: Lý thuyết

Có 4 khái niệm. Mỗi phần gồm giải thích, ví dụ kèm kết quả in ra, và lỗi hay gặp. Với mỗi ví dụ, hãy **đoán kết quả trước**, rồi gõ vào file nháp `thu.py`, chạy `python thu.py` và so sánh. Xong thì xóa `thu.py`.

| Khái niệm | Giải quyết vấn đề gì | Dùng ở bài |
|---|---|---|
| 1. Module | Dùng lại hàm ở nhiều file, không phải chép lại | 1, 3, 4 |
| 2. List comprehension | Lọc và biến đổi list gọn trong 1 dòng | 3, 4 |
| 3. Đọc và ghi file | Lưu dữ liệu để dùng sau khi chương trình tắt | 2, 3 |
| 4. try/except | Gặp dữ liệu hỏng mà chương trình không dừng | 4 |

### 1. Module: dùng lại code giữa các file

#### 1.1. Module là gì?

Mỗi file `.py` là một module, tên module là tên file bỏ đuôi `.py`. Ví dụ, tạo file `sensors.py`:

```python
# file: sensors.py
MAX_DISTANCE = 400          # cm, tầm đo tối đa của cảm biến siêu âm


def cm_to_m(cm):
    """Đổi cm sang m."""
    return cm / 100


def is_valid(cm):
    """Số đo hợp lệ nằm trong khoảng 0 đến MAX_DISTANCE."""
    return 0 < cm <= MAX_DISTANCE
```

File khác nằm **cùng thư mục** có thể dùng lại các hàm và hằng số này.

#### 1.2. Ba cách import

```python
import sensors                         # cách 1: dùng kèm tên module
import sensors as s                    # cách 2: đặt tên ngắn
from sensors import cm_to_m, is_valid  # cách 3: lấy thẳng tên hàm

print(sensors.cm_to_m(250))
print(s.MAX_DISTANCE)
print(cm_to_m(250), is_valid(999))
```
```text
2.5
400
2.5 False
```

| Cách viết | Nên dùng khi |
|---|---|
| `import math` | Muốn nhìn vào là biết hàm đến từ đâu: `math.pi` |
| `import numpy as np` | Tên module dài và dùng nhiều lần (bạn sẽ gặp ở Ngày 4) |
| `from robot_utils import average` | Chỉ cần vài hàm cụ thể |

Tránh viết `from sensors import *`: nó lấy mọi tên trong module, dễ ghi đè lên hàm của bạn mà không báo gì.

#### 1.3. Khác gì `#include` trong C?

| `#include "sensors.h"` | `import sensors` |
|---|---|
| Chép nội dung file vào trước khi biên dịch | **Chạy** file `sensors.py` từ trên xuống, rồi giữ lại các tên đã tạo |
| Cần file `.h` và `.c` | Chỉ cần một file `.py` |
| Gọi thẳng `cm_to_m()` | Gọi `sensors.cm_to_m()`, ít bị trùng tên |

#### 1.4. Vì sao cần `if __name__ == "__main__":`?

Vì `import` chạy cả file, mọi lệnh `print` nằm ngoài hàm cũng sẽ chạy theo. Python cho mỗi file một biến tên là `__name__`:

| Cách chạy | Giá trị của `__name__` trong `bai1.py` |
|---|---|
| `python bai1.py` | `"__main__"` |
| File khác viết `import bai1` | `"bai1"` |

Vì vậy đoạn nằm trong `if __name__ == "__main__":` chỉ chạy khi bạn chạy trực tiếp file đó. Đây là cách bạn đã dùng ở Bài 1 của Ngày 2.

#### 1.5. Lỗi hay gặp

- **`ModuleNotFoundError: No module named 'robot_utils'`**: hai file không nằm cùng thư mục, hoặc gõ sai tên.
- **Viết thừa đuôi file**: `import robot_utils.py` là sai, đúng là `import robot_utils`.
- **Đặt tên file trùng thư viện**: nếu bạn tạo `csv.py` hoặc `random.py`, lệnh `import csv` sẽ lấy nhầm file của bạn.
- **Sửa module mà REPL vẫn dùng bản cũ**: REPL chỉ nạp module một lần. Hãy `exit()` rồi mở lại `python`.

### 2. List comprehension: tạo list trong 1 dòng

#### 2.1. Từ vòng lặp sang một dòng

Ở Ngày 2 bạn lọc nhiễu bằng 4 dòng. List comprehension làm cùng việc đó trong 1 dòng:

```python
readings = [12.1, 30.5, 11.9]

# Cách 1: vòng lặp
clean = []
for r in readings:
    if r <= 20:
        clean.append(r)
print(clean)

# Cách 2: list comprehension
clean = [r for r in readings if r <= 20]
print(clean)
```
```text
[12.1, 11.9]
[12.1, 11.9]
```

#### 2.2. Công thức chung

```
[ biểu_thức   for phần_tử in danh_sách   if điều_kiện ]
      ↑                   ↑                    ↑
 3. đưa gì vào      1. duyệt từng         2. giữ lại
    list mới           phần tử            phần tử nào
```

Đọc theo thứ tự 1, 2, 3: "duyệt từng `r` trong `readings`, nếu `r <= 20` thì đưa `r` vào list mới". Phần `if` có thể bỏ.

#### 2.3. Ba kiểu dùng

```python
cm = [120, 350, 80]

print([x / 100 for x in cm])               # biến đổi tất cả
print([x for x in cm if x > 100])          # chỉ lọc
print([x / 100 for x in cm if x > 100])    # vừa lọc vừa biến đổi
print([i * 10 for i in range(5)])          # tạo list từ range
```
```text
[1.2, 3.5, 0.8]
[120, 350]
[1.2, 3.5]
[0, 10, 20, 30, 40]
```

List gốc `cm` không bị thay đổi, vì mỗi lần như vậy Python tạo một list mới.

#### 2.4. `if` ở cuối khác với `if ... else` ở đầu

```python
cm = [120, 350, 80]

print([x for x in cm if x <= 300])            # if ở cuối: BỎ phần tử không đạt
print([x if x <= 300 else 300 for x in cm])   # if/else ở đầu: THAY giá trị, giữ đủ số lượng
```
```text
[120, 80]
[120, 300, 80]
```

Cách thứ hai gọi là giới hạn giá trị (clamp). Bộ PID ở tuần 5 cũng giới hạn đầu ra như vậy.

#### 2.5. Khi nào không nên dùng?

Nếu bên trong cần nhiều bước, hoặc cần `try/except`, hãy dùng vòng `for` thường, hoặc tách phần đó thành hàm rồi gọi trong list comprehension. Dòng ngắn mà khó đọc thì không đáng.

### 3. Đọc và ghi file

#### 3.1. Mở file với `with open(...)`

```python
with open("log.txt", "w") as f:
    f.write("start\n")
    f.write("v = 0.35\n")

with open("log.txt", "a") as f:
    f.write("stop\n")

with open("log.txt") as f:
    print(f.read())
```
```text
start
v = 0.35
stop

```

- `f` là biến đại diện cho file đang mở, giống `FILE *f` trong C.
- Ra khỏi khối `with` là file tự đóng, kể cả khi giữa chừng có lỗi. Bạn không cần gọi `fclose()`.
- `write()` **không** tự xuống dòng như `print()`, bạn phải tự thêm `\n`.

| Chế độ | Ý nghĩa | File chưa có | File đã có |
|---|---|---|---|
| `"r"` (mặc định) | Đọc | Báo `FileNotFoundError` | Đọc từ đầu |
| `"w"` | Ghi mới | Tạo file | **Xóa sạch nội dung cũ** |
| `"a"` | Ghi thêm | Tạo file | Giữ nội dung cũ, ghi vào cuối |

Cẩn thận với `"w"`: chỉ cần mở file là nội dung cũ đã mất, dù bạn chưa ghi gì.

#### 3.2. Đọc từng dòng

```python
with open("log.txt", "w") as f:
    f.write("12.5\n13.0\n")

with open("log.txt") as f:
    for line in f:
        print(repr(line), "->", repr(line.strip()))
```
```text
'12.5\n' -> '12.5'
'13.0\n' -> '13.0'
```

`repr()` hiện cả ký tự ẩn như `\n`, rất tiện khi debug. `strip()` bỏ khoảng trắng và ký tự xuống dòng ở hai đầu chuỗi.

#### 3.3. Dữ liệu đọc từ file luôn là chuỗi

```python
a = "12.5"
b = "13.0"
print(a + b)                  # nối chuỗi, KHÔNG phải cộng số
print(float(a) + float(b))    # đổi sang số rồi mới cộng
```
```text
12.513.0
25.5
```

Dùng `float()` cho số thực, `int()` cho số nguyên. Lưu ý `int("12.5")` sẽ báo lỗi vì chuỗi đó không phải số nguyên.

#### 3.4. File CSV

CSV là file chữ thường: mỗi dòng là một bản ghi, các cột cách nhau bằng dấu phẩy. Excel mở được, và sau này NumPy cũng đọc được. Thư viện `csv` có sẵn trong Python:

```python
import csv

# Ghi
with open("run.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["pwm", "rpm"])     # dòng tiêu đề
    writer.writerow([100, 82.5])        # mỗi writerow là một dòng
    writer.writerow([150, 121.0])

# Đọc
with open("run.csv", newline="") as f:
    for row in csv.DictReader(f):
        print(row, "-> rpm:", float(row["rpm"]))
```
```text
{'pwm': '100', 'rpm': '82.5'} -> rpm: 82.5
{'pwm': '150', 'rpm': '121.0'} -> rpm: 121.0
```

- `writerow()` nhận **một list**, mỗi phần tử là một cột.
- `DictReader` dùng dòng tiêu đề làm key, nên mỗi dòng dữ liệu trở thành một dict. Viết `row["rpm"]` dễ hiểu hơn `row[1]`, và vẫn đúng nếu sau này đổi thứ tự cột.
- Giá trị trong `row` đều là chuỗi: để ý dấu nháy quanh `'82.5'`.
- Luôn thêm `newline=""` khi mở file CSV, để thư viện `csv` tự xử lý việc xuống dòng.

#### 3.5. File được tạo ở đâu?

`open("temp.csv")` tìm file ở **thư mục terminal đang đứng**, không phải thư mục chứa file `.py`. Kiểm tra bằng lệnh `pwd` trong terminal, hoặc trong Python:

```python
import os
print(os.getcwd())      # thư mục đang đứng
```

Nếu báo `FileNotFoundError` dù bạn chắc chắn đã tạo file, hãy kiểm tra chỗ này đầu tiên.

### 4. Xử lý lỗi với try/except

#### 4.1. Đọc thông báo lỗi trước đã

Khi gặp lỗi mà không xử lý, Python dừng chương trình và in ra một traceback:

```
Traceback (most recent call last):
  File "thu.py", line 3, in <module>
    v = float("ERR")
        ^^^^^^^^^^^^
ValueError: could not convert string to float: 'ERR'
```

Hãy đọc **từ dưới lên**:
1. Dòng cuối cho biết loại lỗi (`ValueError`) và lý do.
2. Dòng phía trên cho biết file nào, dòng số mấy.

#### 4.2. Cách hoạt động

```python
def to_int(text):
    try:
        value = int(text)
        print("đổi được:", value)
        return value
    except ValueError:
        print("bỏ qua:", repr(text))
        return None


to_int("42")
to_int("4x2")
print("chương trình vẫn chạy tiếp")
```
```text
đổi được: 42
bỏ qua: '4x2'
chương trình vẫn chạy tiếp
```

- Không có lỗi: chạy hết khối `try`, bỏ qua khối `except`.
- Có lỗi: dừng `try` **ngay tại dòng bị lỗi**, nhảy xuống `except`. Vì vậy với `"4x2"`, dòng `print("đổi được...")` không được chạy.

Trong C, hàm thường trả về mã lỗi như `-1` hoặc `NULL` và bạn phải tự nhớ kiểm tra. Python thì báo lỗi rõ ràng, nếu bạn không xử lý thì chương trình dừng.

#### 4.3. Các lỗi hay gặp

| Lỗi | Ví dụ gây lỗi |
|---|---|
| `ValueError` | `float("ERR")`, `int("12.5")` |
| `FileNotFoundError` | `open("khong_co.csv")` |
| `KeyError` | `robot["mass"]` khi dict không có key `mass` |
| `IndexError` | `data[10]` khi list chỉ có 5 phần tử |
| `ZeroDivisionError` | `sum(clean) / len(clean)` khi `clean` rỗng |
| `TypeError` | `"12.5" + 1`: cộng chuỗi với số |

#### 4.4. Bắt đúng loại lỗi

```python
def bad(text):
    try:
        return flaot(text)      # gõ sai tên hàm float
    except:                     # bắt mọi lỗi, kể cả lỗi gõ sai
        return None


print(bad("25.1"))
```
```text
None
```

`"25.1"` là dữ liệu tốt nhưng hàm vẫn trả về `None`, và bạn không hề biết mình gõ sai `float`. Nếu viết `except ValueError:`, Python sẽ báo ngay `NameError: name 'flaot' is not defined`.

Hai nguyên tắc:
1. Chỉ bắt loại lỗi mà bạn **đoán trước được** và biết cách xử lý.
2. Chỉ đặt trong `try` những dòng có thể gây ra lỗi đó.

#### 4.5. `None` và cách kiểm tra

`None` nghĩa là "không có giá trị", gần giống `NULL` trong C. Nó thường được dùng để báo rằng số đo bị hỏng:

```python
data = [3.5, None, 0.0, 4.5]

print([v for v in data if v is not None])    # đúng
print([v for v in data if v])                # sai: mất luôn số 0.0
```
```text
[3.5, 0.0, 4.5]
[3.5, 4.5]
```

Python coi `0`, `0.0`, `""`, `[]` và `None` đều là False. Với cảm biến, `0.0` là số đo hợp lệ (ví dụ xe đang đứng yên), nên phải viết rõ `is not None`.

#### 4.6. Khi nào dùng `if`, khi nào dùng `try`?

- Dùng `if` khi kiểm tra trước được dễ dàng: list có rỗng không, số có vượt ngưỡng không.
- Dùng `try` khi khó biết trước: chuỗi có đổi được sang số không, file có mở được không, cổng serial có bị rút ra không.

---

## Phần B: Bài tập

### Bài 1: Viết module `robot_utils.py`

**Đề bài:** viết 3 hàm trong `robot_utils.py`, rồi chạy `bai1.py` để kiểm tra:
- `rpm_to_mps(rpm, wheel_radius)`: chép từ Ngày 2.
- `mps_to_rpm(v, wheel_radius)`: đổi ngược từ m/s sang RPM.
- `average(values)`: tính trung bình; trả về `0.0` nếu list rỗng.

**Hướng giải**
1. Từ v = rpm × 2πr / 60, chuyển vế để có rpm = v × 60 / (2πr). Nhớ đặt ngoặc quanh `2 * math.pi * wheel_radius`.
2. Trong `average`, kiểm tra `len(values) == 0` **trước** khi chia.

**Khung code** (`robot_utils.py`)
```python
def mps_to_rpm(v, wheel_radius):
    return ...            # TODO

def average(values):
    if ...:               # TODO: list rỗng
        return 0.0
    return ...            # TODO
```

**Kết quả mong đợi**
```
100 RPM  = 0.3456 m/s
0.5 m/s  = 144.7 RPM
TB       = 2.0
TB rỗng  = 0.0
```

**Liên hệ thực tế:** `mps_to_rpm` là hàm bạn cần ở tuần 6, để đổi vận tốc mong muốn thành tốc độ quay cho bộ PID.

### Bài 2: Ghi dữ liệu cảm biến ra CSV (`bai2.py`)

**Đề bài:** giả lập cảm biến nhiệt độ đo 100 lần, mỗi lần cách nhau 0.1 giây, giá trị lấy từ `random.gauss(25, 2)` (trung bình 25, độ lệch chuẩn 2). Ghi ra `temp.csv` với 2 cột `time,value`.

**Hướng giải**
1. `random.seed(42)` để lần chạy nào cũng ra cùng một bộ số, dễ so sánh kết quả.
2. Ghi dòng tiêu đề trước vòng lặp, ghi từng dòng dữ liệu trong vòng lặp.
3. Thời gian của lần đo thứ `i` là `i * 0.1`, ghi với 1 chữ số thập phân; nhiệt độ ghi với 2 chữ số.

**Khung code**
```python
with open("temp.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["time", "value"])
    for i in range(100):
        t = ...           # TODO
        value = ...       # TODO
        writer.writerow([f"{t:.1f}", f"{value:.2f}"])
```

**Kết quả mong đợi:** chạy `head -4 temp.csv` thấy
```
time,value
0.0,24.71
0.1,24.65
0.2,24.78
```
và `wc -l temp.csv` ra 101 dòng (1 tiêu đề + 100 dữ liệu).

### Bài 3: Đọc và lọc CSV (`bai3.py`, cần làm xong Bài 1 và Bài 2)

**Đề bài:** đọc `temp.csv`, in số mẫu, trung bình, giá trị nhỏ nhất, lớn nhất, và số mẫu trên 27 độ.

**Hướng giải**
1. `csv.DictReader(f)` trả về mỗi dòng dưới dạng dict: `row["time"]`, `row["value"]`.
2. Đổi sang số: `float(row["value"])`.
3. Lọc bằng list comprehension.
4. Dùng lại `average` từ `robot_utils`.

**Khung code**
```python
with open("temp.csv", newline="") as f:
    for row in csv.DictReader(f):
        values.append(...)               # TODO

hot = [... for ... in ... if ...]        # TODO
```

**Kết quả mong đợi**
```
Số mẫu: 100
TB: 25.12 | min: 19.76 | max: 29.67
Số mẫu > 27 độ: 10
```

### Bài 4: Xử lý lỗi (`bai4.py`)

**Đề bài**
1. `read_values(path)`: đọc cột `value`. Nếu file không tồn tại thì in thông báo và trả về list rỗng.
2. `parse_line(line)`: đổi chuỗi thành `float`. Nếu chuỗi hỏng thì trả về `None`.
3. Dùng `parse_line` xử lý dữ liệu thô `["25.1", "24.8", "ERR", "", "26.0", "2x.4", "25.5"]`, in số dòng hỏng và trung bình các dòng tốt.

**Hướng giải**
1. Đặt phần có thể gây lỗi trong `try`, và `except` đúng loại: `FileNotFoundError` cho hàm 1, `ValueError` cho hàm 2.
2. Khi lọc, viết `if v is not None`, **không** viết `if v`. Với `if v`, số đo `0.0` hợp lệ cũng bị loại vì Python coi 0 là False.

**Khung code**
```python
def parse_line(line):
    try:
        return ...        # TODO
    except ...:           # TODO
        return None
```

**Kết quả mong đợi**
```
Không tìm thấy file: missing.csv
Đọc missing.csv: 0 mẫu
Đọc temp.csv: 100 mẫu
Dòng hỏng: 3 | TB: 25.35
```

**Liên hệ thực tế:** dữ liệu serial từ ESP32 hay bị cắt cụt ở dòng đầu tiên. Tuần 2 bạn sẽ dùng đúng cách này để bỏ qua dòng hỏng.

---

## Commit

```bash
cd ~/robotics-journey
git add week1
git commit -m "Day 3: modules, CSV and error handling"
git push
```

## Tự kiểm tra cuối ngày

1. Mở file bằng `"w"` và `"a"` khác nhau thế nào?
2. Vì sao phải dùng `float()` khi đọc số từ CSV?
3. Viết lại bằng list comprehension: lấy bình phương các số chẵn trong `[1, 2, 3, 4]`.
4. Vì sao nên viết `except ValueError:` thay vì `except:`?
