def quick_heap_sort_plain(arr):
    """Versão sem animação/draw/delay do QuickHeapSort."""

    n = len(arr)
    if n <= 1:
        return

    def partition(lo, hi):
        piv_idx = hi - 1
        pivot = arr[piv_idx]
        i = lo
        for j in range(lo, hi - 1):
            if arr[j] <= pivot:
                arr[i], arr[j] = arr[j], arr[i]
                i += 1
        arr[i], arr[piv_idx] = arr[piv_idx], arr[i]
        return i

    def insertion_sort(lo, hi):
        for i in range(lo + 1, hi):
            key = arr[i]
            j = i - 1
            while j >= lo and arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1
            arr[j + 1] = key

    def sift_down(lo, heap_size, t):
        while True:
            li = 2 * t + 1
            ri = li + 1
            largest = t
            if li < heap_size and arr[lo + li] > arr[lo + largest]:
                largest = li
            if ri < heap_size and arr[lo + ri] > arr[lo + largest]:
                largest = ri
            if largest == t:
                break
            arr[lo + t], arr[lo + largest] = arr[lo + largest], arr[lo + t]
            t = largest

    def heapsort_segment(lo, hi):
        m = hi - lo
        if m <= 1:
            return
        for t in range(m // 2 - 1, -1, -1):
            sift_down(lo, m, t)
        for end in range(m - 1, 0, -1):
            arr[lo], arr[lo + end] = arr[lo + end], arr[lo]
            sift_down(lo, end, 0)

    def quick_heap(lo, hi, SMALL):
        while hi - lo > SMALL:
            k = partition(lo, hi)
            left = k - lo
            right = hi - (k + 1)
            if left <= right:
                heapsort_segment(lo, k)
                lo = k + 1
            else:
                heapsort_segment(k + 1, hi)
                hi = k
        insertion_sort(lo, hi)

    quick_heap(0, n, SMALL=24)


if __name__ == "__main__":
    import random, time
    import statistics

    sizes = [2000]
    small_values = [i for i in range(1, 101)]
    reps = 200

    results = {}
    for SMALL in small_values:
        times = []
        for n in sizes:
            for _ in range(reps):
                arr = [random.randint(0, 10**6) for _ in range(n)]
                start = time.perf_counter()
                # chamada inline com parâmetro SMALL
                def run():
                    quick_heap_sort_plain(arr)
                quick_heap_sort_plain(arr)
                end = time.perf_counter()
                times.append(end - start)
        results[SMALL] = statistics.mean(times)

    print("Benchmark SMALL results (sorted by lowest time):")
    results = dict(sorted(results.items(), key=lambda item: item[1]))
    for k, v in results.items():
        print(f"SMALL={k}: avg {v:.6f} s")
