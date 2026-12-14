"""Đo thời gian thực thi của move_all_to_backup(room) bằng timeit (Phần C, Session 10).

Chạy: python do_thoi_gian.py
"""
import timeit

from ai_phong_thi import move_all_to_backup
from phong_thi import ExamRoom


def make_room(n):
    room = ExamRoom(capacity=30, log_size=5)
    for i in range(n):
        room.waiting.append(f"HV{i:04d}")
    return room


def measure_ms(n, repeat=3):
    timer = timeit.Timer(
        stmt="move_all_to_backup(room)",
        setup="room = make_room(n)",
        globals={
            "move_all_to_backup": move_all_to_backup,
            "make_room": make_room,
            "n": n,
        },
    )
    times = timer.repeat(repeat=repeat, number=1)
    return min(times) * 1000


def main():
    sizes = [25_000, 50_000, 100_000]
    print(f"{'n':>10} | {'Thời gian (ms)':>15} | {'Tỉ lệ so với mức trước':>22}", flush=True)
    print("-" * 55, flush=True)
    prev_ms = None
    for n in sizes:
        ms = measure_ms(n)
        ratio = "-" if prev_ms is None else f"{ms / prev_ms:.2f}x"
        print(f"{n:>10,} | {ms:>15.3f} | {ratio:>22}", flush=True)
        prev_ms = ms


if __name__ == "__main__":
    main()
