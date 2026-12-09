# Bài 3: Tìm nhiễu và tính trung bình sau khi lọc
# Kết quả mong đợi:
#   Nhiễu tại vị trí 3: 30.5
#   Bài 3: TB sau lọc = 12.15

THRESHOLD = 20  # ngưỡng nhiễu: giá trị > THRESHOLD bị coi là nhiễu
readings = [12.1, 12.4, 11.9, 30.5, 12.2]

# Bước 1: in ra vị trí và giá trị nhiễu (dùng enumerate)
for i, r in enumerate(readings):
    pass  # TODO: if r > THRESHOLD thì in "Nhiễu tại vị trí {i}: {r}"

# Bước 2: tạo list clean chỉ chứa giá trị hợp lệ
clean = []
for r in readings:
    pass  # TODO: nếu r <= THRESHOLD thì append vào clean

# Bước 3: tính trung bình của clean, in với 2 chữ số thập phân
# TODO: print(f"Bài 3: TB sau lọc = {...:.2f}")
