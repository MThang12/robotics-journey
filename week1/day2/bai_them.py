# Bài thêm: Phân loại khoảng cách
# Kết quả mong đợi: 5 → STOP, 15 → SLOW, 25 → SLOW, 35 → GO


def classify(distance):
    # TODO: < 10 → "STOP", < 30 → "SLOW", còn lại → "GO"
    # Câu hỏi: nếu kiểm tra < 30 trước < 10 thì chuyện gì xảy ra?
    return "?"


for r in [5, 15, 25, 35]:
    print(f"{r:>4} cm → {classify(r)}")
