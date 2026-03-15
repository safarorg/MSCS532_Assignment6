import random
import time

from selection import randomized_select, deterministic_select


def generate_inputs(n: int, mode: str) -> list[int]:
    if mode == "random":
        return [random.randint(0, 10_000_000) for _ in range(n)]
    if mode == "sorted":
        return list(range(n))
    if mode == "reverse":
        return list(range(n, 0, -1))
    raise ValueError("Unknown mode")


def time_function(func, arr: list[int], k: int, trials: int = 3) -> tuple[float, int]:
    times: list[float] = []
    result = None
    for _ in range(trials):
        data = arr.copy()
        start = time.perf_counter()
        result = func(data, k)
        end = time.perf_counter()
        times.append(end - start)
    return sum(times) / len(times), result  # type: ignore[return-value]


def main() -> None:
    sizes = [1_000, 5_000, 10_000, 50_000]
    modes = ["random", "sorted", "reverse"]

    for n in sizes:
        for mode in modes:
            arr = generate_inputs(n, mode)
            k = n // 2
            t_rand, _ = time_function(randomized_select, arr, k)
            t_det, _ = time_function(deterministic_select, arr, k)
            print(
                f"n={n:6d}, mode={mode:7s}, "
                f"randomized={t_rand:.6f}s, deterministic={t_det:.6f}s"
            )


if __name__ == "__main__":
    main()

