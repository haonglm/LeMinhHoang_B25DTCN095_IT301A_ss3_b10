import random
import timeit


def measure_timsort_cases(n=200000, number=3):
    rng = random.Random(42)

    random_data = [rng.randint(0, n) for _ in range(n)]
    sorted_data = list(range(n))
    reversed_data = list(range(n - 1, -1, -1))

    nearly_sorted = list(range(n))
    swaps = n // 100  # đảo 1% vị trí
    for _ in range(swaps):
        i = rng.randrange(n)
        j = rng.randrange(n)
        nearly_sorted[i], nearly_sorted[j] = nearly_sorted[j], nearly_sorted[i]

    cases = [
        ("Ngẫu nhiên", random_data),
        ("Đã xếp tăng dần", sorted_data),
        ("Xếp ngược", reversed_data),
        ("Gần đã xếp (đảo 1%)", nearly_sorted),
    ]

    print(f"Đo thời gian sorted() trên {n} phần tử (trung bình {number} lần):")
    for label, arr in cases:
        elapsed = timeit.timeit(lambda data=arr: sorted(data), number=number)
        ms = (elapsed / number) * 1000
        print(f"- {label}: {ms:.2f} ms")


def demo_stability():
    print("\nMinh họa tính ổn định (stability) của sorted():")
    players = [
        ["ShadowFox", 2350],
        ["KiraVN", 2350],
        ["Tí Nị", 2100],
        ["Bông", 1980],
        ["Zed99", 1980],
    ]
    ranked = sorted(players, key=lambda p: p[1], reverse=True)
    for idx, (name, score) in enumerate(ranked, start=1):
        print(f"{idx}. {name} - {score} điểm")


if __name__ == "__main__":
    measure_timsort_cases()
    demo_stability()