import random
import time
import statistics

# tenta importar tqdm; se não estiver instalado, cria um fallback simples
try:
    from tqdm import tqdm
except Exception:
    def tqdm(iterable, **kwargs):
        return iterable

def comb_sort(arr, ins_gap):
    a = list(arr)
    n = len(a)
    comparisons = 0
    swaps = 0
    shrink = 1.3
    gap = n
    start = time.perf_counter()

    swapped = True
    while gap > 1 or swapped:
        gap = max(1, int(gap / shrink))

        if gap <= ins_gap:
            for i in range(1, n):
                key = a[i]
                j = i - 1
                while j >= 0:
                    comparisons += 1
                    if a[j] > key:
                        a[j + 1] = a[j]
                        swaps += 1
                        j -= 1
                    else:
                        break
                a[j + 1] = key
            elapsed = time.perf_counter() - start
            return a, comparisons, swaps, elapsed

        swapped = False
        for i in range(0, n - gap):
            comparisons += 1
            if a[i] > a[i + gap]:
                a[i], a[i + gap] = a[i + gap], a[i]
                swaps += 1
                swapped = True

    elapsed = time.perf_counter() - start
    return a, comparisons, swaps, elapsed


def insertion_sort_instrumented(arr):
    a = list(arr)
    n = len(a)
    comparisons = 0
    swaps = 0
    start = time.perf_counter()

    for i in range(1, n):
        key = a[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if a[j] > key:
                a[j + 1] = a[j]
                swaps += 1
                j -= 1
            else:
                break
        a[j + 1] = key

    elapsed = time.perf_counter() - start
    return a, comparisons, swaps, elapsed


def benchmark(ins_gaps_values, n=2000, trials=5, distribution='random', seed=0, show_progress=True):
    rng = random.Random(seed)
    results = []

    desc = f"size={n}"
    iterator = tqdm(ins_gaps_values, desc=desc, unit='gap') if show_progress else ins_gaps_values

    for gap in iterator:
        times = []
        comps = []
        swaps = []
        for t in range(trials):
            if distribution == 'reversed':
                arr = list(range(n, 0, -1))
            elif distribution == 'sorted':
                arr = list(range(n))
            else:
                arr = rng.sample(range(n), n)

            _, c, s, elapsed = comb_sort(arr, gap)
            times.append(elapsed)
            comps.append(c)
            swaps.append(s)

        results.append({
            'gap': gap,
            'time_mean': statistics.mean(times)
        })

    results.sort(key=lambda r: r['time_mean'])
    return results

if __name__ == "__main__":
    import os
    os.system('cls')
    n = 1000
    vals = {}
    for i in range(1, n + 1):
        trials = 500

        gaps_values = [i for i in range(1, (i // 100) + 1)] if i >= 100 else [1]

        if len(gaps_values) > 1:
            res_comb_ins = benchmark(gaps_values, i, trials, distribution='random', seed=42, show_progress=True)
        else:
            print(f"=== For size {i}, best Gap is 1 ===")
        
        best_gap = res_comb_ins[0]['gap'] if len(gaps_values) > 1 else 1
        
        if best_gap not in vals:
            vals[best_gap] = 0
        vals[best_gap] += 1
        
vals = sorted(vals.items(), key=lambda x: x[1], reverse=True)

print("\n=== Best Gaps Found ===")
print("gap\tcount")
for gap, count in vals:
    print(f"{gap}\t{count}")

        
    
