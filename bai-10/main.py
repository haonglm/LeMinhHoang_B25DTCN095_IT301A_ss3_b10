from xep_hang import (
    apply_match,
    benchmark,
    find_player_index,
    make_players,
    rank_fast,
    top_fast,
)

SIZES = (500, 1000, 2000)


def show_menu():
    print()
    print("===== GARENA LIÊN QUÂN - BẢNG XẾP HẠNG MÙA 30 =====")
    print("1. Xem top k")
    print("2. Cập nhật điểm sau trận")
    print("3. Tra cứu hạng")
    print("4. Đo so sánh bản cũ và bản mới")
    print("5. Thoát")


def parse_positive_int(raw_text):
    cleaned = raw_text.strip()
    if cleaned.startswith("+"):
        cleaned = cleaned[1:]
    if not cleaned.isdigit():
        return None
    val = int(cleaned)
    return val if val > 0 else None


def top_menu(players):
    k = parse_positive_int(input("Số người: "))
    if k is None:
        print("Lỗi: Số người phải là số nguyên dương")
        return
    top_list = top_fast(players, k)
    if not top_list:
        print("Danh sách người chơi trống.")
        return
    for idx, (name, score) in enumerate(top_list, start=1):
        print(f"{idx}. {name} - {score} điểm")


def update_menu(players):
    name_text = input("Tên người chơi: ")
    delta_text = input("Điểm trận (+/-): ")
    try:
        player = apply_match(players, name_text, delta_text)
        rank = rank_fast(players, player[0])
        print(f"{player[0]} có {player[1]} điểm, hạng {rank}/{len(players)}.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def lookup_menu(players):
    name_text = input("Tên người chơi: ")
    idx = find_player_index(players, name_text)
    if idx == -1:
        print(f"Không có người chơi {name_text.strip()}")
        return
    real_name, score = players[idx]
    rank = rank_fast(players, real_name)
    print(f"Hạng của {real_name}: {rank}/{len(players)} ({score} điểm).")


def benchmark_menu():
    rows = benchmark(SIZES, number=10)
    print("n | bản cũ (ms) | bản mới (ms)")
    prev_old = None
    prev_new = None
    for n, ms_old, ms_new in rows:
        old_col = f"{ms_old:.1f}" if not prev_old else f"{ms_old:.1f} (x{ms_old / prev_old:.1f})"
        new_col = f"{ms_new:.2f}" if not prev_new else f"{ms_new:.2f} (x{ms_new / prev_new:.1f})"
        print(f"{n} | {old_col} | {new_col}")
        prev_old = ms_old
        prev_new = ms_new


def main():
    players = make_players()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            top_menu(players)
        elif choice == "2":
            update_menu(players)
        elif choice == "3":
            lookup_menu(players)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã khóa bảng xếp hạng. GG!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()