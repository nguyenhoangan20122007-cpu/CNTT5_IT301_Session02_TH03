import re


SAMPLE_PASSENGERS = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Võ Thanh Hà", 32],
    ["QT609", "Đỗ Quang Tùng", 0],
]
BAGGAGE_LIMIT = 20


def make_passengers():
    return [p[:] for p in SAMPLE_PASSENGERS]

def format_passenger(p):
    return f"{p[0]} | {p[1]} | {p[2]} kg"

def normalize_code(text):
    if not re.fullmatch(r"[A-Za-z]{2}[0-9]{3}", code):
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")
    return code.upper()


def parse_count(text):
    try:
        count = int(text)
    except ValueError:
        raise ValueError("Số hành khách phải là số nguyên dương") from None
    if count <= 0:
        raise ValueError("Số hành khách phải là số nguyên dương")
    return count


def first_k(passengers, k):
    return passengers[:k]


def last_k(passengers, k):
    start = max(0, len(passengers) - k)
    return passengers[start:]


def find_linear(passengers, code):
    for comparisons, passenger in enumerate(passengers, start=1):
        if passenger[0] == code:
            return passenger, comparisons
    return None, len(passengers)


def find_early_stop(passengers, code):
    for comparisons, passenger in enumerate(passengers, start=1):
        current_code = passenger[0]
        if current_code == code:
            return passenger, comparisons
        if current_code > code:
            return None, comparisons
    return None, len(passengers)


def check_in(passengers, code_text, name, kg_text):
    code = normalize_code(code_text)
    insert_at = len(passengers)
    for index, passenger in enumerate(passengers):
        current_code = passenger[0]
        if current_code == code:
            raise ValueError(f"Mã đặt chỗ {code} đã check-in")
        if current_code > code:
            insert_at = index
            break

    name = name.strip()
    if not name:
        raise ValueError("Họ tên không được để trống")
    try:
        kg = int(kg_text)
    except ValueError:
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg") from None
    if not 0 <= kg <= 40:
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")

    passengers.insert(insert_at, [code, name, kg])
    return insert_at + 1


def baggage_stats(passengers):
    total_kg = 0
    over_limit = 0
    for _, _, kg in passengers:
        total_kg += kg
        if kg > BAGGAGE_LIMIT:
            over_limit += 1
    return total_kg, over_limit
