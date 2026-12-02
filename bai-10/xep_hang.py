import timeit

SAMPLE_PLAYERS = [
    ["ShadowFox", 2350],
    ["KiraVN", 2350],
    ["Tí Nị", 2100],
    ["Bông", 1980],
    ["Zed99", 1980],
    ["MèoMun", 1520],
]


def make_players():
    """Có sẵn. Trả về bản sao 6 người chơi mẫu."""
    return [player[:] for player in SAMPLE_PLAYERS]


def make_big_players(n):
    """Có sẵn. Danh sách giả lập n người chơi."""
    return [[f"Player{k:06d}", (k * 37) % 3000] for k in range(n)]


def top_slow(players, k):
    """Có sẵn (không sửa)."""
    if k <= 0 or not players:
        return []
    ranked = sorted(players, key=lambda p: p[1], reverse=True)
    return [p[:] for p in ranked[:k]]


def rank_slow(players, name):
    """Có sẵn (không sửa)."""
    target = name.strip().lower()
    ranked = sorted(players, key=lambda p: p[1], reverse=True)
    for idx, p in enumerate(ranked):
        if p[0].strip().lower() == target:
            return idx + 1
    return None


def find_player_index(players, name):
    """Tìm chỉ số người chơi theo tên (không phân biệt hoa thường); trả về -1 nếu không thấy."""
    if not isinstance(name, str):
        return -1
    target = name.strip().lower()
    if not target:
        return -1
    for idx, player in enumerate(players):
        if player[0].strip().lower() == target:
            return idx
    return -1


def top_fast(players, k):
    """
    Trả về top k người chơi: điểm cao trước, bằng điểm giữ người đăng ký trước.
    Không gọi top_slow và không làm thay đổi players.
    """
    if k <= 0 or not players:
        return []
    # Timsort của Python là thuật toán sắp xếp ổn định nên khi key bằng nhau
    # thứ tự xuất hiện trước trong players được giữ nguyên
    ranked = sorted(players, key=lambda player: player[1], reverse=True)
    return [player[:] for player in ranked[:k]]


def rank_fast(players, name):
    """
    Tra cứu hạng của người chơi trong O(n), KHÔNG sắp xếp và KHÔNG gọi rank_slow.
    Trả về thứ hạng (1-based) hoặc None nếu không tìm thấy.
    """
    target_idx = find_player_index(players, name)
    if target_idx == -1:
        return None

    _, target_score = players[target_idx]
    better_or_tie_before = 0
    for idx, (_, score) in enumerate(players):
        if score > target_score:
            better_or_tie_before += 1
        elif score == target_score and idx < target_idx:
            better_or_tie_before += 1

    return better_or_tie_before + 1


def parse_delta(delta_text):
    """Chuyển chuỗi điểm trận thành int trong [-100, 100]; trả về None nếu không hợp lệ."""
    if not isinstance(delta_text, str):
        return None
    cleaned = delta_text.strip()
    if not cleaned:
        return None
    sign = 1
    if cleaned[0] in ("+", "-"):
        if cleaned[0] == "-":
            sign = -1
        cleaned = cleaned[1:]
    if not cleaned.isdigit():
        return None
    value = sign * int(cleaned)
    if value < -100 or value > 100:
        return None
    return value


def apply_match(players, name_text, delta_text):
    """
    Cập nhật điểm cho người chơi (điểm không xuống dưới 0).
    Trả về list người chơi [tên, điểm_mới] hoặc ném ValueError.
    """
    idx = find_player_index(players, name_text)
    if idx == -1:
        cleaned_name = name_text.strip() if isinstance(name_text, str) else ""
        raise ValueError(f"Không có người chơi {cleaned_name}")

    delta = parse_delta(delta_text)
    if delta is None:
        raise ValueError("Điểm trận phải là số nguyên từ -100 đến 100")

    players[idx][1] = max(0, players[idx][1] + delta)
    return players[idx]


def benchmark(sizes=(500, 1000, 2000), number=10):
    """Đo thời gian (ms) của rank_slow và rank_fast trên make_big_players(n)."""
    rows = []
    for n in sizes:
        big_players = make_big_players(n)
        target_name = big_players[n // 2][0]
        t_slow = timeit.timeit(lambda p=big_players, nm=target_name: rank_slow(p, nm), number=number)
        t_fast = timeit.timeit(lambda p=big_players, nm=target_name: rank_fast(p, nm), number=number)
        rows.append((n, (t_slow / number) * 1000, (t_fast / number) * 1000))
    return rows