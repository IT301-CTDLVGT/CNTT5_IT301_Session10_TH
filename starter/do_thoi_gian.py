"""Đo thời gian move_all_to_backup theo kích thước hàng chờ n = 25 000, 50 000, 100 000."""
import timeit
from phong_thi import ExamRoom
from ai_phong_thi import move_all_to_backup


def measure(n, repeats=3):
    """Trả về thời gian chạy nhỏ nhất (giây) của move_all_to_backup với n thí sinh."""
    codes = [f"HV{i:06d}" for i in range(n)]

    def run_once():
        room = ExamRoom(capacity=50)
        room.waiting.extend(codes)
        move_all_to_backup(room)

    times = timeit.repeat(run_once, number=1, repeat=repeats)
    return min(times)


def main():
    sizes = [25_000, 50_000, 100_000]
    results = []
    print(f"{'n':>10} | {'thời gian (s)':>14} | {'tỉ lệ so với mức trước':>22}")
    print("-" * 54)
    prev = None
    for n in sizes:
        elapsed = measure(n)
        ratio = f"{elapsed / prev:.2f}x" if prev is not None else "-"
        print(f"{n:>10,} | {elapsed:>14.6f} | {ratio:>22}")
        results.append((n, elapsed))
        prev = elapsed
    print(f"\nTỉ lệ n=100,000 / n=25,000 (n tăng 4x): {results[-1][1] / results[0][1]:.2f}x")


if __name__ == "__main__":
    main()
