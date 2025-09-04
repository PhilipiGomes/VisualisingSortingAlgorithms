import random
import time
from collections import deque
import statistics


# Geradores de listas
def make_list(pattern, n):
    if pattern == "Random":
        return list(random.sample(range(1, n + 1), n))
    elif pattern == "Asc":
        return list(range(1, n + 1))
    elif pattern == "Desc":
        return list(range(n, 0, -1))
    elif pattern == "ManySimilar":
        return [random.choice([i for i in range(1, n // 5 + 1)]) for _ in range(n)]
    elif pattern == "PipeOrgan":
        half = list(range(n // 2))
        return half + half[::-1]
    elif pattern == "AlmostSorted":
        arr = list(range(n))
        for _ in range(n // 100):
            i, j = random.sample(range(n), 2)
            arr[i], arr[j] = arr[j], arr[i]
        return arr
    elif pattern == "ScrambledTail":
        arr = list(range(n))
        tail = arr[n // 5 :]
        random.shuffle(tail)
        return arr[: n // 5] + tail
    elif pattern == "ScrambledHead":
        arr = list(range(n))
        head = arr[: n // 5]
        random.shuffle(head)
        return head + arr[n // 5 :]
    elif pattern == "N-2Equal":
        arr = [1] * n
        arr[0], arr[1] = 0, 2
        random.shuffle(arr)
        return arr
    elif pattern == "OddsOrdered,EvensScrambled":
        odds = list(range(1, n, 2))
        evens = list(range(0, n, 2))
        random.shuffle(evens)
        arr = []
        for o, e in zip(odds, evens):
            arr.append(o)
            arr.append(e)
        if len(odds) > len(evens):
            arr.append(odds[-1])
        return arr

    elif pattern == "OddsOrdered,EvensReverse":
        odds = list(range(1, n, 2))
        evens = list(range(0, n, 2))[::-1]
        arr = []
        for o, e in zip(odds, evens):
            arr.append(o)
            arr.append(e)
        if len(odds) > len(evens):
            arr.append(odds[-1])
        return arr
    else:
        raise ValueError("Padrão inválido")


def hybrid_radix_quick_ins(arr):
    """
    In-place Hybrid Radix-Quick-Insertion (fully animated):
      - Quicksort 3-way (Dijkstra) with robust pivot-by-sample.
      - For integer slices with small-ish range -> LSD radix by passes,
        animating *each pass*.
      - For small slices -> insertion sort.
    """

    import time
    import random
    import math
    from collections import deque

    if not arr:
        return

    n = len(arr)
    if n <= 1:
        return

    sorting = True

    # tunables
    INSERTION_THRESHOLD = 16
    RADIX_BUCKET_THRESHOLD = 64
    RADIX_RANGE_FACTOR = 8
    SAMPLE_MIN = 5

    def try_animate_swap(i, j):
        if i == j:
            return
        vi, vj = arr[i], arr[j]

        arr[i], arr[j] = arr[j], arr[i]

    def insertion_sort_inplace(l, r):
        """Stable insertion sort on arr[l:r] using adjacent swaps (animated)."""
        for i in range(l + 1, r):
            if not sorting:
                return
            j = i
            while j > l:
                if arr[j - 1] <= arr[j]:
                    break
                try_animate_swap(j - 1, j)
                j -= 1

    def lsd_radix_pass_animated(l, r, byte, offset):
        """One LSD byte pass on arr[l:r], animated distribution + write-back.
        Uses a temporary buffer but shows per-element movement intent and writes.
        Returns nothing; arr[l:r] becomes the pass result.
        """
        size = r - l
        if size <= 1:
            return
        # Build unsigned view for the slice (once per pass; cheap compared to draw)
        # We only need current values; offset accounts for negatives.
        unsigned = [arr[i] + offset for i in range(l, r)]
        # Counting for the current byte
        counts = [0] * 256
        for v in unsigned:
            counts[(v >> (byte * 8)) & 0xFF] += 1
        # Prefix sums to positions
        pos = [0] * 256
        s = 0
        for i in range(256):
            pos[i] = s
            s += counts[i]
        # Stable distribution into out-buffer, with draw of intent
        out = [0] * size
        for idx, v in enumerate(unsigned):
            b = (v >> (byte * 8)) & 0xFF
            dst = pos[b]
            pos[b] += 1
            out[dst] = v - offset
        # Write-back into arr with per-cell highlight
        for i, v in enumerate(out):
            if not sorting:
                return
            if arr[l + i] != v:
                arr[l + i] = v

    def should_use_radix(l, r):
        size = r - l
        if size < RADIX_BUCKET_THRESHOLD:
            return False
        # integer-only slice?
        for x in arr[l:r]:
            if type(x) is not int:
                return False
        mn = min(arr[l:r])
        mx = max(arr[l:r])
        return (mx - mn) <= RADIX_RANGE_FACTOR * size

    def lsd_radix_sort_slice_animated(l, r):
        """Run full LSD radix on arr[l:r] with per-pass animation."""
        if r - l <= 1:
            return
        mn = min(arr[l:r])
        mx = max(arr[l:r])
        offset = -mn if mn < 0 else 0
        # Compute bytes needed for unsigned view
        maxv = max((arr[i] + offset) for i in range(l, r))
        bytes_needed = (maxv.bit_length() + 7) // 8
        for byte in range(bytes_needed):
            if not sorting:
                return
            lsd_radix_pass_animated(l, r, byte, offset)

    def choose_pivot_index(l, r):
        """Median-of-sample pivot selection inside [l, r)."""
        m = r - l
        sample_size = min(m, max(SAMPLE_MIN, int(math.sqrt(m))))
        if sample_size >= m:
            sub = arr[l:r]
            sub_sorted = sorted(sub)
            med = sub_sorted[len(sub_sorted) // 2]
            for i in range(l, r):
                if arr[i] == med:
                    return i
            return l
        sample_indices = random.sample(range(l, r), sample_size)
        sample = [arr[i] for i in sample_indices]
        sample.sort()
        med = sample[len(sample) // 2]
        for i in range(l, r):
            if arr[i] == med:
                return i
        return l

    def quick3_inplace(l, r):
        """Quicksort 3-way in-place with animation and hybrid fallbacks."""
        if not sorting:
            return
        size = r - l
        if size <= 1:
            return
        if size <= INSERTION_THRESHOLD:
            insertion_sort_inplace(l, r)
            return

        # Radix for small-range integer slices, with full pass animation
        if should_use_radix(l, r):
            lsd_radix_sort_slice_animated(l, r)
            return

        # Choose pivot and move to l
        piv_idx = choose_pivot_index(l, r)
        if piv_idx != l:
            try_animate_swap(l, piv_idx)
        pivot = arr[l]

        # Dijkstra 3-way (correct variant):
        # Maintain: arr[l..lt-1] < pivot, arr[lt..i-1] == pivot, arr[gt+1..r-1] > pivot
        lt = l
        i = l + 1
        gt = r - 1
        while i <= gt:
            if not sorting:
                return
            if arr[i] < pivot:
                try_animate_swap(lt + 1, i)
                lt += 1
                i += 1
            elif arr[i] > pivot:
                try_animate_swap(i, gt)
                gt -= 1
            else:
                i += 1
        # place pivot into its equal block start
        try_animate_swap(l, lt)

        # Recursively sort partitions <pivot and >pivot
        quick3_inplace(l, lt)
        quick3_inplace(gt + 1, r)

    quick3_inplace(0, n)


def hybrid_radix_quick_insv2(arr):
    """
    Versão otimizada do híbrido Radix/3-way-Quicksort/Insertion.
    Retorna None (ordenado in-place). Se animate_swap for fornecido, é chamado para cada swap.
    """

    INSERTION_THRESHOLD = 16
    RADIX_BUCKET_THRESHOLD = 64
    RADIX_RANGE_FACTOR = 8
    SAMPLE_MIN = 5
    animate_swap = None
    draw = None
    stop = None

    if not arr or len(arr) <= 1:
        return

    n = len(arr)
    _arr = arr  # local alias para micro-otimização

    def should_stop():
        return stop is not None and stop()

    def do_swap(i, j):
        if i == j:
            return
        _arr[i], _arr[j] = _arr[j], _arr[i]
        if animate_swap:
            animate_swap(i, j)

    def binary_search_left(l, r, key):
        # encontra menor índice em [l..r) onde key < arr[idx] (insertion position)
        while l < r:
            m = (l + r) // 2
            if _arr[m] <= key:
                l = m + 1
            else:
                r = m
        return l

    def insertion_sort_inplace(l, r):
        # usa binary insertion + deslocamento por slice (quando possível)
        for i in range(l + 1, r):
            if should_stop():
                return
            key = _arr[i]
            pos = binary_search_left(l, i, key)
            if pos == i:
                continue
            # desloca blocos: arr[pos+1:i+1] = arr[pos:i]
            if animate_swap:
                # se animação necessária, realiza deslocamento elemento-a-elemento chamando animate_swap
                j = i
                while j > pos:
                    _arr[j] = _arr[j - 1]
                    animate_swap(j, j - 1)
                    j -= 1
                _arr[pos] = key
                # (não chamo animate_swap(pos, i) aqui porque já animamos os deslocamentos)
            else:
                # caminho rápido: slice copy
                _arr[pos + 1 : i + 1] = _arr[pos:i]
                _arr[pos] = key

    def should_use_radix(l, r):
        size = r - l
        if size < RADIX_BUCKET_THRESHOLD:
            return False
        # quick sample to check integer-only and range:
        sample_len = min(size, 32)
        step = max(1, size // sample_len)
        sample_vals = [_arr[l + i] for i in range(0, size, step)][:sample_len]
        if not all(isinstance(x, int) for x in sample_vals):
            return False
        # compute min/max once over full slice (we need accurate values)
        mn = min(_arr[l:r])
        mx = max(_arr[l:r])
        return (mx - mn) <= RADIX_RANGE_FACTOR * size

    def lsd_radix_sort_slice(l, r):
        size = r - l
        if size <= 1:
            return
        mn = min(_arr[l:r])
        offset = -mn if mn < 0 else 0
        # compute maxv once
        maxv = max((_arr[i] + offset) for i in range(l, r))
        bytes_needed = (maxv.bit_length() + 7) // 8
        out = [0] * size
        # Reuse counts and positions
        for byte in range(bytes_needed):
            if should_stop():
                return
            counts = [0] * 256
            shift = byte * 8
            for i in range(l, r):
                v = _arr[i] + offset
                counts[(v >> shift) & 0xFF] += 1
            # prefix sums
            pos = [0] * 256
            s = 0
            for k in range(256):
                pos[k] = s
                s += counts[k]
            # stable distribution
            for i in range(l, r):
                v = _arr[i] + offset
                b = (v >> shift) & 0xFF
                out[pos[b]] = v - offset
                pos[b] += 1
            # write-back (fast path if no animate)
            if animate_swap:
                # element-by-element with animate hook where value changes
                for i, v in enumerate(out):
                    if should_stop():
                        return
                    idx = l + i
                    if _arr[idx] != v:
                        _arr[idx] = v
                        animate_swap(
                            idx, idx
                        )  # convenção: chamar para destacar posição reescrita
            else:
                _arr[l:r] = out[:]  # copy back

    def choose_pivot_index(l, r):
        m = r - l
        if m <= 9:
            # small slice: median directly
            sub = sorted((_arr[i] for i in range(l, r)))
            med = sub[len(sub) // 2]
            for i in range(l, r):
                if _arr[i] == med:
                    return i
            return l
        # Tukey ninther for large m (> 40); else median-of-three
        if m > 40:

            def median_of_three(a, b, c):
                A, B, C = _arr[a], _arr[b], _arr[c]
                if A < B:
                    if B < C:
                        return b
                    return a if A >= C else c
                else:
                    if A < C:
                        return a
                    return b if B >= C else c

            step = max(1, m // 8)
            a = median_of_three(l, l + step, l + 2 * step)
            b = median_of_three(l + 3 * step, l + 4 * step, l + 5 * step)
            c = median_of_three(r - 1 - 2 * step, r - 1 - step, r - 1)
            return median_of_three(a, b, c)
        # median-of-three
        mid = l + (m // 2)
        a, b, c = l, mid, r - 1
        # return index of median value among a,b,c
        A, B, C = _arr[a], _arr[b], _arr[c]
        if A < B:
            if B < C:
                return b
            return a if A >= C else c
        else:
            if A < C:
                return a
            return b if B >= C else c

    # iterative stack-based quicksort
    stack = [(0, n)]
    while stack:
        l, r = stack.pop()
        if should_stop():
            return
        size = r - l
        if size <= 1:
            continue
        if size <= INSERTION_THRESHOLD:
            insertion_sort_inplace(l, r)
            continue
        if should_use_radix(l, r):
            lsd_radix_sort_slice(l, r)
            continue

        # choose pivot and move to l
        piv_idx = choose_pivot_index(l, r)
        if piv_idx != l:
            do_swap(l, piv_idx)
        pivot = _arr[l]

        # 3-way Dijkstra partitioning
        lt = l  # arr[l..lt-1] < pivot
        i = l + 1  # arr[lt..i-1] == pivot
        gt = r - 1  # arr[gt+1..r-1] > pivot
        while i <= gt:
            if should_stop():
                return
            ai = _arr[i]
            if ai < pivot:
                do_swap(lt + 1, i)
                lt += 1
                i += 1
            elif ai > pivot:
                do_swap(i, gt)
                gt -= 1
            else:
                i += 1
        # put pivot in place (swap l and lt)
        do_swap(l, lt)

        # push larger partition first to keep stack small
        left_size = lt - l
        right_size = r - (gt + 1)
        # push bigger then smaller
        if left_size > right_size:
            if left_size > 0:
                stack.append((l, lt))
            if right_size > 0:
                stack.append((gt + 1, r))
        else:
            if right_size > 0:
                stack.append((gt + 1, r))
            if left_size > 0:
                stack.append((l, lt))


def verify_sort(arr):
    for i in range(1, len(arr)):
        if arr[i] < arr[i-1]:
            return False
    return True

# Benchmark
patterns = [
    "Random",
    "Asc",
    "Desc",
    "ManySimilar",
    "PipeOrgan",
    "AlmostSorted",
    "ScrambledTail",
    "ScrambledHead",
    "N-2Equal",
    "OddsOrdered,EvensScrambled",
    "OddsOrdered,EvensReverse",
]

N = 2048
REPEATS = 1000

results = {}
for pattern in patterns:
    times = []
    for _ in range(REPEATS):
        arr = make_list(pattern, N)
        start = time.perf_counter()
        hybrid_radix_quick_ins(arr)
        end = time.perf_counter()
        if verify_sort(arr):
            times.append(end - start)
    avg_time = statistics.mean(times)
    results[pattern] = avg_time
    print(f"{pattern}: {avg_time:.3e} s")

print("\n--- Análise ---")
fastest = min(results, key=results.get)
slowest = max(results, key=results.get)
print(f"Mais rápido: {fastest} ({results[fastest]:.3e} s)")
print(f"Mais lento: {slowest} ({results[slowest]:.3e} s)")
