import time
import bisect
import heapq
import math
import itertools
import random

SORT_ALGOS = {}


def register(name, complexity):
    def decorator(func):
        SORT_ALGOS[name] = (func, complexity)
        return func

    return decorator


@register("Selection Sort", "O(n²)")
def selection(self):
    n = len(self.arr)
    for i in range(n):
        if not self.sorting:
            return
        m = i
        for j in range(i + 1, n):
            if not self.sorting:
                return
            self.comparisons += 1
            if self.arr[j] < self.arr[m]:
                m = j
            self.draw({i: (0, 255, 0), j: (255, 0, 0), m: (0, 0, 255)})
            time.sleep(self.delay)
        if m != i:
            # swap manual com animação
            if not self.sorting:
                return
            self.draw({i: (255, 0, 0), m: (255, 0, 0)})
            time.sleep(self.delay)
            self.animate_swap(i, m)
            self.swaps += 1
            self.writes += 2
            self.draw({i: (0, 255, 0), m: (0, 255, 0)})
            time.sleep(self.delay)


@register("Flipped Selection Sort", "O(n²)")
def flip_selection(self):
    def flip(k):
        i = 0
        while i < k:
            if not self.sorting:
                return
            time.sleep(self.delay)
            self.animate_swap(i, k)
            self.swaps += 1
            self.writes += 2
            i += 1
            k -= 1

    n = len(self.arr)
    for i in range(n):
        if not self.sorting:
            return
        m = i
        for j in range(n - 1, i, -1):
            if not self.sorting:
                return
            self.comparisons += 1
            if self.arr[j] > self.arr[m]:
                m = j
            self.draw({i: (0, 255, 0), j: (255, 0, 0), m: (0, 0, 255)})
            time.sleep(self.delay)
        if m != i:
            # swap manual com animação
            if not self.sorting:
                return
            self.draw({i: (255, 0, 0), m: (255, 0, 0)})
            time.sleep(self.delay)
            self.animate_swap(i, m)
            self.swaps += 1
            self.writes += 2
            self.draw({i: (0, 255, 0), m: (0, 255, 0)})
            time.sleep(self.delay)
    time.sleep(self.delay)
    flip(n - 1)


@register("Max Selection Sort", "O(n²)")
def max_selection(self):
    n = len(self.arr)
    for i in range(n - 1, 0, -1):
        if not self.sorting:
            return
        m = i
        for j in range(0, i + 1):
            if not self.sorting:
                return
            self.comparisons += 1
            if self.arr[j] > self.arr[m]:
                m = j
            self.draw({i: (0, 255, 0), j: (255, 0, 0), m: (0, 0, 255)})
            time.sleep(self.delay)
        if m != i:
            # swap manual com animação
            if not self.sorting:
                return
            self.draw({i: (255, 0, 0), m: (255, 0, 0)})
            time.sleep(self.delay)
            self.animate_swap(i, m)
            self.swaps += 1
            self.writes += 2
            self.draw({i: (0, 255, 0), m: (0, 255, 0)})
            time.sleep(self.delay)


@register("Double Selection Sort", "O(n²)")
def double_selection(self):
    n = len(self.arr)
    for i in range(n // 2):
        if not self.sorting:
            return
        min_idx = i
        max_idx = i
        for j in range(i + 1, n - i):
            if not self.sorting:
                return
            self.comparisons += 1
            if self.arr[j] < self.arr[min_idx]:
                min_idx = j
            elif self.arr[j] > self.arr[max_idx]:
                max_idx = j
            self.draw(
                {
                    i: (0, 255, 0),
                    j: (255, 0, 0),
                    min_idx: (0, 0, 255),
                    max_idx: (255, 255, 0),
                }
            )
            time.sleep(self.delay)

        # Troca o mínimo para a posição i (swap manual)
        if min_idx != i:
            if not self.sorting:
                return
            self.draw({i: (255, 0, 0), min_idx: (255, 0, 0)})
            time.sleep(self.delay)
            self.arr[i], self.arr[min_idx] = self.arr[min_idx], self.arr[i]
            self.swaps += 1
            self.writes += 2
            self.draw({i: (0, 255, 0), min_idx: (0, 255, 0)})
            time.sleep(self.delay)
            # Se o elemento máximo estava no início, atualize o índice
            if max_idx == i:
                max_idx = min_idx

        # Troca o máximo para a posição n-1-i (swap manual)
        last = n - 1 - i
        if max_idx != last:
            if not self.sorting:
                return
            self.draw({last: (255, 0, 0), max_idx: (255, 0, 0)})
            time.sleep(self.delay)
            self.arr[last], self.arr[max_idx] = self.arr[max_idx], self.arr[last]
            self.swaps += 1
            self.writes += 2
            self.draw({last: (0, 255, 0), max_idx: (0, 255, 0)})
            time.sleep(self.delay)


@register("Insertion Sort", "O(n²)")
def insertion(self):
    n = len(self.arr)
    for i in range(1, n):
        if not self.sorting:
            return
        key = self.arr[i]
        j = i - 1
        while j >= 0 and self.arr[j] > key:
            if not self.sorting:
                return
            self.comparisons += 1
            self.arr[j + 1] = self.arr[j]
            self.writes += 1
            self.draw({j: (255, 0, 0), j + 1: (0, 255, 0)})
            time.sleep(self.delay)
            j -= 1
        self.arr[j + 1] = key
        self.writes += 1
        self.draw({j + 1: (0, 0, 255)})
        time.sleep(self.delay)


@register("Binary Insertion Sort", "O(n²)")
def binary_insertion(self):
    for i in range(1, len(self.arr)):
        if not self.sorting:
            return

        key = self.arr[i]
        lo, hi = 0, i

        # Busca binária para encontrar a posição de inserção
        while lo < hi:
            if not self.sorting:
                return
            mid = (lo + hi) // 2
            self.comparisons += 1
            self.draw({mid: (255, 0, 0), i: (0, 255, 0)})
            time.sleep(self.delay)

            if key < self.arr[mid]:
                hi = mid
            else:
                lo = mid + 1

        # Move os elementos para abrir espaço para o 'key'
        j = i
        while j > lo:
            if not self.sorting:
                return
            self.arr[j] = self.arr[j - 1]
            self.writes += 1
            self.draw({j: (255, 0, 0), j - 1: (0, 255, 0)})
            time.sleep(self.delay)
            j -= 1

        self.arr[lo] = key
        self.writes += 1
        self.draw({lo: (0, 255, 0)})
        time.sleep(self.delay)


@register("Bubble Sort", "O(n²)")
def bubble(self):
    n = len(self.arr)
    for _ in range(n):
        swapped = False
        if not self.sorting:
            return
        # a cada iteração, o maior elemento "borbulha" até a posição n−1−i
        for j in range(n - 1):
            if not self.sorting:
                return
            self.comparisons += 1
            # anima comparação
            self.draw({j: (255, 0, 0), j + 1: (0, 255, 0)})
            time.sleep(self.delay)
            if self.arr[j] > self.arr[j + 1]:
                # swap manual
                self.draw({j: (255, 0, 0), j + 1: (255, 0, 0)})
                time.sleep(self.delay)
                self.arr[j], self.arr[j + 1] = self.arr[j + 1], self.arr[j]
                swapped = True
                self.swaps += 1
                self.writes += 2
                self.draw({j: (0, 255, 0), j + 1: (0, 255, 0)})
                time.sleep(self.delay)
        if not swapped:
            break


@register("Optimized Bubble Sort", "O(n²)")
def optimized_bubble(self):
    n = len(self.arr)
    while n > 0:
        if not self.sorting:
            return
        new_n = 0  # última posição de troca
        swapped = False
        for i in range(1, n):
            if not self.sorting:
                return
            self.comparisons += 1
            self.draw({i: (255, 0, 0), i - 1: (0, 255, 0)})
            time.sleep(self.delay)
            if self.arr[i - 1] > self.arr[i]:
                # swap manual
                self.draw({i - 1: (255, 0, 0), i: (255, 0, 0)})
                time.sleep(self.delay)
                self.arr[i - 1], self.arr[i] = self.arr[i], self.arr[i - 1]
                self.swaps += 1
                self.writes += 2
                new_n = i  # atualiza última troca
                swapped = True
                self.draw({i - 1: (0, 255, 0), i: (0, 255, 0)})
                time.sleep(self.delay)
        if not swapped:
            break
        n = new_n  # reduz o espaço a ser verificado
        
        
        
@register("More Optimized Bubble Sort", "O(n²)")
def more_optimized_bubble(self):
    """Bubble sort otimizado com marcação de pares ativos + corte por último swap.

    - Mantém um vetor `active[i]` para o par (i,i+1).
    - Em cada passe, checa apenas pares ativos e somente até `pair_limit`,
      que é ajustado para cobrir a vizinhança do último swap (incluindo i+1).
    - Quando ocorre swap em (i,i+1), marca pares vizinhos (i-1) e (i+1)
      para o próximo passe.
    """
    import time

    if not hasattr(self, "arr"):
        return
    arr = self.arr
    n = len(arr)
    if n <= 1:
        return

    _draw = getattr(self, "draw", None)
    _animate = getattr(self, "animate_swap", None)
    _delay = getattr(self, "delay", 0)

    def do_compare(i, j):
        try:
            self.comparisons += 1
        except Exception:
            pass
        # desenha apenas se houver draw / delay (evita overhead em benchmarks)
        if _draw and _delay:
            try:
                _draw({i: (255, 0, 0), j: (0, 255, 0)})
            except Exception:
                pass
            try:
                time.sleep(_delay)
            except Exception:
                pass

    def do_swap(i, j):
        if i == j:
            return False
        ai, aj = arr[i], arr[j]
        swapped = False
        if callable(_animate):
            try:
                _animate(i, j)
                # algumas implementações de animate já fazem a troca
                if arr[i] == aj and arr[j] == ai:
                    swapped = True
            except Exception:
                swapped = False
        if not swapped:
            arr[i], arr[j] = arr[j], arr[i]
            if _draw and _delay:
                try:
                    _draw({i: (0, 0, 255), j: (0, 0, 255)})
                except Exception:
                    pass
                try:
                    time.sleep(_delay / 2)
                except Exception:
                    pass
            swapped = True
        if swapped:
            try:
                self.swaps += 1
                self.writes += 2
            except Exception:
                pass
        return swapped

    # active[i] corresponde ao par (i, i+1)
    active = [True] * max(0, n - 1)

    # pair_limit é o limite exclusivo de pares a verificar: iteramos i em [0, pair_limit)
    pair_limit = max(0, n - 1)

    # enquanto houver pares ativos (dentro do pair_limit) e o algoritmo não for interrompido
    while pair_limit > 0 and any(active[:pair_limit]) and getattr(self, "sorting", True):
        next_active = [False] * max(0, n - 1)
        swapped_any = False

        # novo limite baseado no último swap: aqui usamos 0 e acumulamos o máximo(i+2)
        # porque queremos o rightmost swap (para não perder swaps à direita).
        new_pair_limit = 0

        # percorre índices de pares somente até pair_limit (excl.)
        for i in range(0, pair_limit):
            if not active[i]:
                continue
            if not getattr(self, "sorting", True):
                return
            j = i + 1

            # comparação
            do_compare(i, j)

            if arr[i] > arr[j]:
                did = do_swap(i, j)
                if did:
                    swapped_any = True
                    # marcar pares vizinhos para próxima iteração: (i-1) e (i+1)
                    if i - 1 >= 0:
                        next_active[i - 1] = True
                    if i + 1 < n - 1:
                        next_active[i + 1] = True
                    # Queremos que pair_limit >= i; armazenamos o máximo
                    if i > new_pair_limit:
                        new_pair_limit = i
            # caso sem swap, nada a reativar

        if not swapped_any:
            break

        # clip do limite ao máximo de pares existente
        pair_limit = min(new_pair_limit if new_pair_limit > 0 else max(0, n - 1), max(0, n - 1))
        active = next_active



@register("Cocktail Shaker Sort", "O(n²)")
def cocktail(self):
    n = len(self.arr)
    start = 0
    while self.sorting:
        swapped = False
        for i in range(0, n - 1):
            if not self.sorting:
                return
            self.comparisons += 1
            self.draw({i: (255, 0, 0), i + 1: (0, 255, 0)})
            time.sleep(self.delay)
            if self.arr[i] > self.arr[i + 1]:
                # swap manual
                self.draw({i: (255, 0, 0), i + 1: (255, 0, 0)})
                time.sleep(self.delay)
                self.arr[i], self.arr[i + 1] = self.arr[i + 1], self.arr[i]
                swapped = True
                self.swaps += 1
                self.writes += 2
                self.draw({i: (0, 255, 0), i + 1: (0, 255, 0)})
                time.sleep(self.delay)
        for i in range(n - 1, 0, -1):
            if not self.sorting:
                return
            self.comparisons += 1
            self.draw({i: (255, 0, 0), i - 1: (0, 255, 0)})
            time.sleep(self.delay)
            if self.arr[i] < self.arr[i - 1]:
                self.draw({i: (255, 0, 0), i - 1: (255, 0, 0)})
                time.sleep(self.delay)
                self.arr[i], self.arr[i - 1] = self.arr[i - 1], self.arr[i]
                swapped = True
                self.swaps += 1
                self.writes += 2
                self.draw({i: (0, 255, 0), i - 1: (0, 255, 0)})
                time.sleep(self.delay)
        if not swapped:
            break
        start += 1


@register("Optimized Cocktail Shaker Sort", "O(n²)")
def optimized_cocktail(self):
    n = len(self.arr)
    new_n_max = n
    new_n_min = 0
    start, end = 0, n - 1
    swapped = True
    while swapped and self.sorting:
        swapped = False
        for i in range(start, end):
            if not self.sorting:
                return
            self.comparisons += 1
            self.draw({i: (255, 0, 0), i + 1: (0, 255, 0)})
            time.sleep(self.delay)
            if self.arr[i] > self.arr[i + 1]:
                # swap manual
                self.draw({i: (255, 0, 0), i + 1: (255, 0, 0)})
                time.sleep(self.delay)
                self.arr[i], self.arr[i + 1] = self.arr[i + 1], self.arr[i]
                self.swaps += 1
                self.writes += 2
                new_n_max = i
                swapped = True
                self.draw({i: (0, 255, 0), i + 1: (0, 255, 0)})
                time.sleep(self.delay)
        end = new_n_max
        if not swapped:
            break
        swapped = False
        for i in range(end, start, -1):
            if not self.sorting:
                return
            self.comparisons += 1
            self.draw({i: (255, 0, 0), i - 1: (0, 255, 0)})
            time.sleep(self.delay)
            if self.arr[i] < self.arr[i - 1]:
                self.draw({i: (255, 0, 0), i - 1: (255, 0, 0)})
                time.sleep(self.delay)
                self.arr[i], self.arr[i - 1] = self.arr[i - 1], self.arr[i]
                self.swaps += 1
                self.writes += 2
                new_n_min = i
                swapped = True
                self.draw({i: (0, 255, 0), i - 1: (0, 255, 0)})
                time.sleep(self.delay)
        start = new_n_min


@register("More Optimized Cocktail Shaker Sort", "O(n²)")
def more_optimized_cocktail(self):
    """
    Cocktail Shaker Sort otimizado com pares ativos e menos alocações.

    Estratégia:
    - active[i] indica se devemos checar o par (i, i+1).
    - next_forward / next_backward são arrays reutilizáveis para marcar pares
      afetados durante os passes forward e backward.
    - Forward: processa pares ativos da esquerda para a direita; em swaps marca
      vizinhos (i-1) e (i) em next_forward.
    - Backward: processa apenas indices marcados em next_forward (direita->esquerda);
      em swaps marca vizinhos em next_backward.
    - Ao final, combina next_forward e next_backward para formar a nova lista active.
    - Repete até não haver pares ativos ou self.sorting ficar False.
    """
    import time

    if not hasattr(self, "arr"):
        return
    arr = self.arr
    n = len(arr)
    if n <= 1:
        return

    _draw = getattr(self, "draw", None)
    _animate = getattr(self, "animate_swap", None)
    _delay = getattr(self, "delay", 0)

    # active[i] corresponde ao par (i, i+1)
    active = [True] * (n - 1)
    next_forward = [False] * (n - 1)
    next_backward = [False] * (n - 1)

    def do_compare(i, j):
        try:
            self.comparisons += 1
        except Exception:
            pass
        if _draw:
            try:
                _draw({i: (255, 0, 0), j: (0, 255, 0)})
            except Exception:
                pass
        if _delay:
            try:
                time.sleep(_delay)
            except Exception:
                pass

    def do_swap(i, j):
        """Faz o swap usando animate_swap quando disponível; retorna True se houve troca."""
        if i == j:
            return False
        ai, aj = arr[i], arr[j]
        swapped = False
        if callable(_animate):
            try:
                _animate(i, j)
                # alguns hooks já fazem a troca; detectamos por valores
                if arr[i] == aj and arr[j] == ai:
                    swapped = True
            except Exception:
                swapped = False
        if not swapped:
            arr[i], arr[j] = arr[j], arr[i]
            if _draw:
                try:
                    _draw({i: (0, 0, 255), j: (0, 0, 255)})
                except Exception:
                    pass
            if _delay:
                try:
                    time.sleep(max(0.005, _delay / 4))
                except Exception:
                    pass
            swapped = True
        if swapped:
            try:
                self.swaps += 1
                self.writes += 2
            except Exception:
                pass
        return swapped

    # contador rápido do número de pares ativos (evita any(active) custoso)
    active_count = n - 1

    # loop principal
    while active_count > 0 and getattr(self, "sorting", True):
        swapped_any = False

        # --- Forward pass (left -> right) sobre pares ativos ---
        #    marca em next_forward os pares que precisarão ser verificados no backward pass
        for i in range(0, n - 1):
            if not active[i]:
                continue
            if not getattr(self, "sorting", True):
                return
            j = i + 1
            do_compare(i, j)
            if arr[i] > arr[j]:
                if do_swap(i, j):
                    swapped_any = True
                    # pares que podem ser afetados: (i-1,i) e (i,i+1) -> índices i-1 e i
                    if i - 1 >= 0:
                        next_forward[i - 1] = True
                    next_forward[i] = True

        if not swapped_any:
            break

        # --- Backward pass (right -> left) usando next_forward como guia ---
        swapped_backward = False
        # percorre do fim para o início para preservar o comportamento 'shaker'
        for i in range(n - 2, -1, -1):
            if not next_forward[i]:
                continue
            if not getattr(self, "sorting", True):
                return
            j = i + 1
            do_compare(i, j)
            if arr[i] > arr[j]:
                if do_swap(i, j):
                    swapped_backward = True
                    # pares afetados na próxima forward: (i-1,i) e (i,i+1)
                    if i - 1 >= 0:
                        next_backward[i - 1] = True
                    next_backward[i] = True

        # --- monta active para próxima iteração e limpa arrays auxiliares ---
        new_active_count = 0
        for k in range(n - 1):
            val = next_forward[k] or next_backward[k]
            active[k] = val
            if val:
                new_active_count += 1
            # reset in-place para reuso
            next_forward[k] = False
            next_backward[k] = False

        active_count = new_active_count
        
        
# @register("Even More Optimized Cocktail Shaker Sort", "O(n²)")
def even_more_optimized_cocktail(self):
    """
    Híbrido:
      - Forward: lógica de More Optimized Bubble (pares ativos + pair_limit).
      - Backward: lógica do Optimized Cocktail (ajusta start via new_n_min).
      - Reconstrói 'active' a partir de next_forward e ajusta start/end.
    Correções: usa last_swap_pos = i no forward e new_n_min = i no backward.
    """
    import time

    if not hasattr(self, "arr"):
        return
    arr = self.arr
    n = len(arr)
    if n <= 1:
        return

    _draw = getattr(self, "draw", None)
    _animate = getattr(self, "animate_swap", None)
    _delay = getattr(self, "delay", 0)

    # cada índice i corresponde ao par (i, i+1), 0..n-2
    active = [True] * max(0, n - 1)
    next_forward = [False] * max(0, n - 1)

    start, end = 0, n - 1       # elementos válidos em [start, end]; pares válidos start..end-1
    pair_limit = max(0, n - 1)  # limite exclusivo de pares a verificar (índice de par)

    def do_compare(i, j):
        try:
            self.comparisons += 1
        except Exception:
            pass
        if _draw and _delay:
            try:
                _draw({i: (255, 0, 0), j: (0, 255, 0)})
            except Exception:
                pass
            try:
                time.sleep(_delay)
            except Exception:
                pass

    def do_swap(i, j):
        if i == j:
            return False
        ai, aj = arr[i], arr[j]
        swapped_local = False
        if callable(_animate):
            try:
                _animate(i, j)
                if arr[i] == aj and arr[j] == ai:
                    swapped_local = True
            except Exception:
                swapped_local = False
        if not swapped_local:
            arr[i], arr[j] = arr[j], arr[i]
            if _draw and _delay:
                try:
                    _draw({i: (0, 0, 255), j: (0, 0, 255)})
                except Exception:
                    pass
                try:
                    time.sleep(max(0.005, _delay / 2))
                except Exception:
                    pass
            swapped_local = True
        if swapped_local:
            try:
                self.swaps += 1
                self.writes += 2
            except Exception:
                pass
        return swapped_local

    # Main loop
    while getattr(self, "sorting", True):
        # limpa next_forward na janela relevante
        for k in range(start, end):
            next_forward[k] = False

        # --- FORWARD pass ---
        last_swap_pos = None
        upper = min(pair_limit, end)
        swapped_any_forward = False

        for i in range(start, upper):
            if not getattr(self, "sorting", True):
                return
            if not active[i]:
                continue
            j = i + 1
            do_compare(i, j)
            if arr[i] > arr[j]:
                if do_swap(i, j):
                    swapped_any_forward = True
                    # marcar pares vizinhos para próxima iteração: (i-1), (i+1)
                    if i - 1 >= 0:
                        next_forward[i - 1] = True
                    if i + 1 < n - 1:
                        next_forward[i + 1] = True
                    # sobrescreve com posição do último swap (rightmost swap)
                    last_swap_pos = i

        if not swapped_any_forward:
            return  # array ordenado

        # ajustar end com o último swap (rightmost)
        if last_swap_pos is not None:
            end = last_swap_pos
        if end <= start:
            return

        # garantir que pair_limit cubra até a nova borda direita
        pair_limit = end

        # --- BACKWARD pass ---
        swapped_any_backward = False
        new_n_min = start
        back_start = end
        if back_start < start + 1:
            back_start = start + 1

        for i in range(back_start, start, -1):
            if not getattr(self, "sorting", True):
                return
            # comparação
            do_compare(i, i - 1)
            if arr[i] < arr[i - 1]:
                if do_swap(i, i - 1):
                    swapped_any_backward = True
                    # marcar apenas o par à esquerda (i-2) para próximo forward, se válido
                    idx = i - 2
                    if idx >= 0:
                        next_forward[idx] = True
                    # sobrescreve new_n_min com i (último swap visto no backward)
                    new_n_min = i

        # ajustar start
        start = new_n_min
        if start >= end:
            return

        # reconstruir 'active' a partir de next_forward no intervalo [start, end)
        for k in range(0, n - 1):
            if start <= k < end:
                active[k] = bool(next_forward[k])
            else:
                active[k] = False

        # se não houver pares ativos na nova janela, terminamos
        if not any(active[start:end]) if start < end else True:
            return





@register("Exchange Sort", "O(n²)")
def exchange_sort(self):
    n = len(self.arr)
    for start in range(n - 1):
        if not self.sorting:
            return
        i = start
        for j in range(i + 1, n):
            if not self.sorting:
                return
            self.comparisons += 1
            if self.arr[i] > self.arr[j]:
                # swap manual (já feito por atribuição)
                self.arr[i], self.arr[j] = self.arr[j], self.arr[i]
                self.swaps += 1
                self.writes += 2
                self.draw({i: (255, 0, 0), j: (255, 0, 0)})
                time.sleep(self.delay)


@register("Merge Sort", "O(n log n)")
def merge_sort(self):
    n = len(self.arr)
    if n <= 1:
        return

    def merge(lo, mid, hi):
        i, j = lo, mid
        buf = []
        # merge com contagem de comparações e animação
        while i < mid and j < hi and self.sorting:
            self.comparisons += 1
            self.draw({i: (255, 0, 0), j: (0, 255, 0)})
            time.sleep(self.delay)
            if self.arr[i] <= self.arr[j]:
                self.auxWrites += 1
                buf.append(self.arr[i])
                i += 1
            else:
                self.auxWrites += 1
                buf.append(self.arr[j])
                j += 1

        while i < mid and self.sorting:
            self.auxWrites += 1
            buf.append(self.arr[i])
            i += 1
        while j < hi and self.sorting:
            self.auxWrites += 1
            buf.append(self.arr[j])
            j += 1

        # escreve de volta no segmento [lo, hi)
        for k, val in enumerate(buf):
            if not self.sorting:
                return
            idx = lo + k
            self.arr[idx] = val
            self.writes += 1
            # anima escrita
            self.draw({idx: (0, 0, 255)})
            time.sleep(self.delay)

    def merge_sort_rec(lo, hi):
        if hi - lo <= 1 or not self.sorting:
            return
        mid = lo + ((hi - lo) // 2)
        merge_sort_rec(lo, mid)
        merge_sort_rec(mid, hi)
        merge(lo, mid, hi)

    merge_sort_rec(0, n)


@register("Weave Merge Sort", "O(n log n)")
def weave_merge_sort(self):
    import time

    # In-place weave merge sort (in-shuffle algorithm) with local insertion
    def weave(lo, mid, hi):
        # In-place in-shuffle of arr[lo:hi]
        length = hi - lo
        half = length // 2
        for t in range(half):
            if not self.sorting:
                return
            src = mid + t
            dest = lo + 2 * t + 1
            temp = self.arr[src]
            # shift [dest..src-1] right by one
            for k in range(src, dest, -1):
                if not self.sorting:
                    return
                self.arr[k] = self.arr[k - 1]
                self.writes += 1
                self.draw({k: (0, 255, 255), k - 1: (255, 255, 0)})
                time.sleep(self.delay)
            # place temp
            self.arr[dest] = temp
            self.writes += 1
            self.draw({dest: (0, 255, 0)})
            time.sleep(self.delay)

    def insertion_sort(lo, hi):
        for i in range(lo + 1, hi):
            if not self.sorting:
                return
            key = self.arr[i]
            j = i
            while j > lo and self.arr[j - 1] > key:
                if not self.sorting:
                    return
                self.comparisons += 1
                self.arr[j] = self.arr[j - 1]
                self.writes += 1
                self.draw({j: (255, 0, 0), j - 1: (0, 255, 0)})
                time.sleep(self.delay)
                j -= 1
            self.arr[j] = key
            self.writes += 1
            self.draw({j: (0, 255, 0)})
            time.sleep(self.delay)

    def _weave_merge(lo, hi):
        if hi - lo <= 1 or not self.sorting:
            return
        mid = (lo + hi) // 2
        _weave_merge(lo, mid)
        _weave_merge(mid, hi)
        weave(lo, mid, hi)
        # after weaving this segment, perform insertion to correct local order
        insertion_sort(lo, hi)

    # begin recursive weave-merge
    _weave_merge(0, len(self.arr))


@register("Quick Sort", "O(n log n)")
def quick_sort(self):
    def swap_and_animate(i, j):
        if not self.sorting:
            return
        self.draw({i: (255, 0, 0), j: (255, 0, 0)})
        time.sleep(self.delay)
        self.arr[i], self.arr[j] = self.arr[j], self.arr[i]
        self.swaps += 1
        self.writes += 2
        self.draw({i: (0, 255, 0), j: (0, 255, 0)})
        time.sleep(self.delay)

    def _qsort(low, high):
        if low < high and self.sorting:
            pivot = self.arr[(low + high) // 2]
            i, j = low, high
            while i <= j and self.sorting:
                while i <= high and self.arr[i] < pivot:
                    self.comparisons += 1
                    i += 1
                while j >= low and self.arr[j] > pivot:
                    self.comparisons += 1
                    j -= 1
                if i <= j and self.sorting:
                    swap_and_animate(i, j)
                    i += 1
                    j -= 1
                if not self.sorting:
                    return
                self.draw({(low + high) // 2: (171, 30, 147)})
            _qsort(low, j)
            _qsort(i, high)

    _qsort(0, len(self.arr) - 1)
    

# @register("Median-of-Three Optimized Intro Sort (Hoare 3-way + no-counting)", "O(n log n)")
def mdt_intro_sort(self):
    import time, math, random, heapq

    if not hasattr(self, "arr"):
        return
    arr = self.arr
    n = len(arr)
    if n <= 1:
        return

    # parâmetros (ajustáveis)
    INSERTION_THRESHOLD = 24
    HEAP_THRESHOLD = 64
    DUPLICATE_FRAC_THRESHOLD = 0.25
    MANY_SIMILAR_UNIQ_FRAC = 0.05

    _draw = getattr(self, "draw", None)
    _delay = getattr(self, "delay", 0)
    _animate = getattr(self, "animate_swap", None)
    sorting_flag = lambda: getattr(self, "sorting", True)

    def sleep_delay():
        if _delay:
            try:
                time.sleep(_delay)
            except Exception:
                pass

    def draw_map_safe(dm):
        if _draw and dm:
            try:
                _draw(dm)
            except Exception:
                pass

    def inc_comparison(k=1):
        try:
            self.comparisons += k
        except Exception:
            pass

    def inc_writes(k=1):
        try:
            self.writes += k
        except Exception:
            pass

    def inc_swaps(k=1):
        try:
            self.swaps += k
        except Exception:
            pass

    def do_swap(i, j):
        if i == j:
            return
        vi, vj = arr[i], arr[j]
        swapped = False
        if callable(_animate):
            try:
                _animate(i, j)
                sleep_delay()
                if arr[i] == vj and arr[j] == vi:
                    swapped = True
            except Exception:
                swapped = False
        if not swapped:
            draw_map_safe({i: (255, 0, 0), j: (255, 0, 0)})
            sleep_delay()
            arr[i], arr[j] = arr[j], arr[i]
            draw_map_safe({i: (0, 255, 0), j: (0, 255, 0)})
        inc_swaps(1)
        inc_writes(2)
        sleep_delay()

    # ----------------- pequenas rotinas de ordenação -----------------
    def insertion_sort(lo, hi):
        for i in range(lo + 1, hi + 1):
            if not sorting_flag():
                return
            key = arr[i]
            j = i - 1
            while j >= lo:
                inc_comparison(1)
                draw_map_safe({j: (255, 0, 0), j + 1: (0, 255, 0)})
                sleep_delay()
                if arr[j] > key:
                    arr[j + 1] = arr[j]
                    inc_writes(1)
                    j -= 1
                else:
                    break
            arr[j + 1] = key
            inc_writes(1)
            draw_map_safe({j + 1: (0, 255, 0)})
            sleep_delay()

    def heap_sort_list(lst):
        """Heap-sort usando heapq (usa heap, sem counting)."""
        if not lst:
            return []
        h = lst[:]
        heapq.heapify(h)
        out = [heapq.heappop(h) for _ in range(len(h))]
        return out

    def heapsort_range(left, right):
        size = right - left + 1
        if size <= 1:
            return
        def heapify_down(offset, heap_size, idx_rel):
            while True:
                li = offset + 2 * idx_rel + 1
                ri = li + 1
                largest_rel = idx_rel
                if li < offset + heap_size:
                    inc_comparison(1)
                    if arr[li] > arr[offset + largest_rel]:
                        largest_rel = li - offset
                if ri < offset + heap_size:
                    inc_comparison(1)
                    if arr[ri] > arr[offset + largest_rel]:
                        largest_rel = ri - offset
                if largest_rel == idx_rel:
                    break
                do_swap(offset + idx_rel, offset + largest_rel)
                idx_rel = largest_rel
        # construir heap
        for t in range((size // 2) - 1, -1, -1):
            if not sorting_flag():
                return
            heapify_down(left, size, t)
        # extrair
        for end in range(right, left, -1):
            if not sorting_flag():
                return
            do_swap(left, end)
            heapify_down(left, end - left, 0)

    # ----------------- detectores / correções rápidas (sem counting) -----------------
    def is_concatenated_sorted_halves(lo, hi):
        size = hi - lo + 1
        if size < 8:
            return None
        mid = lo + (size // 2)
        for i in range(lo + 1, mid):
            if arr[i] < arr[i - 1]:
                return None
        for i in range(mid + 1, hi + 1):
            if arr[i] < arr[i - 1]:
                return None
        return mid

    def merge_with_buffer(lo, mid, hi):
        left = arr[lo:mid]
        right = arr[mid:hi+1]
        i = j = 0
        out = []
        while i < len(left) and j < len(right):
            if not sorting_flag():
                return
            inc_comparison(1)
            if left[i] <= right[j]:
                out.append(left[i]); i += 1
            else:
                out.append(right[j]); j += 1
        if i < len(left):
            out.extend(left[i:])
        if j < len(right):
            out.extend(right[j:])
        for k, v in enumerate(out):
            idx = lo + k
            if not sorting_flag():
                return
            if arr[idx] != v:
                arr[idx] = v
                inc_writes(1)
                if _draw:
                    draw_map_safe({idx: (0, 0, 255)})
                sleep_delay()
            else:
                if _draw:
                    draw_map_safe({idx: (0, 255, 0)})
                sleep_delay()

    def detect_sorted_swapped(lo, hi):
        size = hi - lo + 1
        if size < 4:
            return None
        drops = [i for i in range(lo, hi) if arr[i] > arr[i+1]]
        if len(drops) != 1:
            return None
        idx = drops[0] + 1
        valid = True
        for i in range(lo+1, idx):
            if arr[i] < arr[i-1]:
                valid = False; break
        for i in range(idx+1, hi+1):
            if arr[i] < arr[i-1]:
                valid = False; break
        if not valid:
            return None
        return idx

    def apply_rotation_fix(idx):
        if idx <= 0:
            return
        a = arr[idx:] + arr[:idx]
        for i, v in enumerate(a):
            if not sorting_flag():
                return
            if arr[i] != v:
                arr[i] = v
                inc_writes(1)
                if _draw:
                    draw_map_safe({i: (0, 0, 255)})
                sleep_delay()
            else:
                if _draw:
                    draw_map_safe({i: (0, 255, 0)})
                sleep_delay()

    def is_odds_evens_interleaved(lo, hi):
        size = hi - lo + 1
        if size < 4:
            return None
        a0 = arr[lo:hi+1:2]
        a1 = arr[lo+1:hi+1:2]
        ok0 = all(a0[i] <= a0[i+1] for i in range(len(a0)-1)) if len(a0)>1 else True
        ok1 = all(a1[i] <= a1[i+1] for i in range(len(a1)-1)) if len(a1)>1 else True
        if ok0 and (not ok1):
            return (0, a0, a1)
        if ok1 and (not ok0):
            return (1, a1, a0)
        if ok0 and ok1:
            return (0, a0, a1)
        return None

    def fix_odds_evens_interleaved(lo, hi, parity, seqA, seqB):
        # seqA is ordered; sort seqB using insertion or heap
        A = list(seqA)
        B = list(seqB)
        if len(B) <= INSERTION_THRESHOLD:
            # insertion-like sort for B (simple)
            for ii in range(1, len(B)):
                key = B[ii]; jj = ii - 1
                while jj >= 0 and B[jj] > key:
                    B[jj+1] = B[jj]; jj -= 1
                B[jj+1] = key
        else:
            B = heap_sort_list(B)
        # interleave
        out = []
        ia = ib = 0
        total_len = hi - lo + 1
        for pos in range(total_len):
            if (pos % 2) == parity:
                if ia < len(A):
                    out.append(A[ia]); ia += 1
                else:
                    if ib < len(B):
                        out.append(B[ib]); ib += 1
            else:
                if ib < len(B):
                    out.append(B[ib]); ib += 1
                else:
                    if ia < len(A):
                        out.append(A[ia]); ia += 1
        # write back
        for k, v in enumerate(out):
            idx = lo + k
            if not sorting_flag():
                return
            if arr[idx] != v:
                arr[idx] = v
                inc_writes(1)
                if _draw:
                    draw_map_safe({idx: (0, 0, 255)})
                sleep_delay()
            else:
                if _draw:
                    draw_map_safe({idx: (0, 255, 0)})
                sleep_delay()

    def detect_many_similar(lo, hi):
        size = hi - lo + 1
        if size < 16:
            return False
        sample = min(64, size)
        step = max(1, size // sample)
        sample_vals = [arr[lo + i] for i in range(0, size, step)][:sample]
        unique = len(set(sample_vals))
        if unique <= max(2, size * MANY_SIMILAR_UNIQ_FRAC):
            return True
        return False

    # ----------------- pivôs e partições -----------------
    def choose_pivot_index(lo, hi):
        size = hi - lo + 1
        if size <= 9:
            a = lo; b = lo + (size // 2); c = hi
            A, B, C = arr[a], arr[b], arr[c]
            if A < B:
                if B < C:
                    return b
                return c if A < C else a
            else:
                if A < C:
                    return a
                return c if B < C else b
        step = max(1, size // 8)
        def med3(i, j, k):
            x, y, z = arr[i], arr[j], arr[k]
            if x < y:
                if y < z:
                    return j
                return k if x < z else i
            else:
                if x < z:
                    return i
                return k if y < z else j
        i1 = med3(lo, lo + step, lo + 2 * step)
        i2 = med3(lo + 3 * step, lo + 4 * step, min(lo + 5 * step, hi))
        i3 = med3(max(hi - 2 * step, lo), max(hi - step, lo), hi)
        return med3(i1, i2, i3)

    def hoare_partition_lr(lo, hi, pivot_val, pivot_mark_idx=None):
        if pivot_mark_idx is not None:
            draw_map_safe({pivot_mark_idx: (171, 30, 147)})
            sleep_delay()
        i = lo - 1
        j = hi + 1
        while True:
            while True:
                i += 1
                if not sorting_flag():
                    return i - 1
                inc_comparison(1)
                draw_map_safe({i: (255, 0, 0)})
                sleep_delay()
                if arr[i] >= pivot_val:
                    break
            while True:
                j -= 1
                if not sorting_flag():
                    return j
                inc_comparison(1)
                draw_map_safe({j: (0, 255, 0)})
                sleep_delay()
                if arr[j] <= pivot_val:
                    break
            if i >= j:
                return j
            do_swap(i, j)

    def hoare_three_way_inplace(lo, hi, pivot_val, pivot_mark_idx=None):
        if pivot_mark_idx is not None:
            draw_map_safe({pivot_mark_idx: (171, 30, 147)})
            sleep_delay()
        lt = lo; i = lo; gt = hi
        while i <= gt and sorting_flag():
            inc_comparison(1)
            draw_map_safe({i: (255, 0, 0)})
            sleep_delay()
            if arr[i] < pivot_val:
                do_swap(lt, i); lt += 1; i += 1
            elif arr[i] > pivot_val:
                do_swap(i, gt); gt -= 1
            else:
                i += 1
        return lt, gt + 1

    def stable_three_way_partition(lo, hi, pivot_val):
        less = []; equal = []; greater = []
        for k in range(lo, hi + 1):
            if not sorting_flag():
                return lo, lo
            inc_comparison(1)
            v = arr[k]
            if v < pivot_val:
                less.append(v)
            elif v > pivot_val:
                greater.append(v)
            else:
                equal.append(v)
        idx = lo
        for v in less: arr[idx] = v; inc_writes(1); idx += 1
        for v in equal: arr[idx] = v; inc_writes(1); idx += 1
        for v in greater: arr[idx] = v; inc_writes(1); idx += 1
        lt_end = lo + len(less)
        gt_start = lo + len(less) + len(equal)
        return lt_end, gt_start

    # ----------------- main introsort loop -----------------
    maxdepth = int(math.log2(max(2, n))) * 2
    stack = [(0, n - 1, maxdepth)]
    while stack and sorting_flag():
        lo, hi, depth = stack.pop()
        if lo >= hi:
            continue
        size = hi - lo + 1

        # fast-paths (sem counting)
        mid = is_concatenated_sorted_halves(lo, hi)
        if mid is not None:
            merge_with_buffer(lo, mid, hi)
            continue

        rot_idx = detect_sorted_swapped(lo, hi)
        if rot_idx is not None:
            apply_rotation_fix(rot_idx)
            continue

        od = is_odds_evens_interleaved(lo, hi)
        if od is not None:
            parity, a0, a1 = od
            fix_odds_evens_interleaved(lo, hi, parity, a0, a1)
            continue

        # many-similar -> use heapsort (ou insertion se pequeno)
        if detect_many_similar(lo, hi):
            if size <= INSERTION_THRESHOLD:
                insertion_sort(lo, hi)
            else:
                heapsort_range(lo, hi)
            continue

        # fallback small / nearly sorted / reverse / pipe-organ / depth-limit
        if size <= INSERTION_THRESHOLD:
            insertion_sort(lo, hi)
            continue

        def is_nearly_sorted_local(lo2, hi2, max_inv_frac=0.02):
            inv = 0; last = arr[lo2]; limit = int((hi2 - lo2 + 1) * max_inv_frac) + 2
            for k in range(lo2 + 1, hi2 + 1):
                if arr[k] < last:
                    inv += 1
                    if inv > limit:
                        return False
                last = arr[k]
            return True
        def is_reverse_sorted_local(lo2, hi2):
            for k in range(lo2 + 1, hi2 + 1):
                if arr[k] > arr[k - 1]:
                    return False
            return True
        def is_pipe_organ_local(lo2, hi2):
            if hi2 - lo2 < 6: return False
            peak = lo2
            for i2 in range(lo2 + 1, hi2 + 1):
                if arr[i2] > arr[peak]:
                    peak = i2
            if peak == lo2 or peak == hi2: return False
            for i2 in range(lo2, peak):
                if arr[i2] >= arr[i2 + 1]:
                    return False
            for i2 in range(peak, hi2):
                if arr[i2] <= arr[i2 + 1]:
                    return False
            return True

        if is_nearly_sorted_local(lo, hi):
            insertion_sort(lo, hi)
            continue
        if is_reverse_sorted_local(lo, hi):
            i, j = lo, hi
            while i < j:
                do_swap(i, j); i += 1; j -= 1
            continue
        if size >= HEAP_THRESHOLD and is_pipe_organ_local(lo, hi):
            heapsort_range(lo, hi)
            continue
        if depth <= 0:
            heapsort_range(lo, hi)
            continue

        # choose pivot and partition
        piv_idx = choose_pivot_index(lo, hi)
        pivot_val = arr[piv_idx]
        draw_map_safe({piv_idx: (171, 30, 147)})
        sleep_delay()

        samp = min(11, size)
        sample_idxs = [lo + (i * (size - 1) // (samp - 1)) for i in range(samp)]
        sample_vals = [arr[idx] for idx in sample_idxs]
        dup_frac = 1.0 - (len(set(sample_vals)) / float(len(sample_vals)))

        if dup_frac >= DUPLICATE_FRAC_THRESHOLD:
            if getattr(self, "require_stable", False):
                lt_end, gt_start = stable_three_way_partition(lo, hi, pivot_val)
            else:
                lt_end, gt_start = hoare_three_way_inplace(lo, hi, pivot_val, pivot_mark_idx=piv_idx)
            left_sz = lt_end - lo
            right_sz = hi - gt_start + 1
            if left_sz < right_sz:
                if gt_start <= hi:
                    stack.append((gt_start, hi, depth - 1))
                if lo <= lt_end - 1:
                    stack.append((lo, lt_end - 1, depth - 1))
            else:
                if lo <= lt_end - 1:
                    stack.append((lo, lt_end - 1, depth - 1))
                if gt_start <= hi:
                    stack.append((gt_start, hi, depth - 1))
        else:
            j = hoare_partition_lr(lo, hi, pivot_val, pivot_mark_idx=piv_idx)
            left_sz = j - lo + 1
            right_sz = hi - (j + 1) + 1
            if left_sz < right_sz:
                if j + 1 <= hi:
                    stack.append((j + 1, hi, depth - 1))
                if lo <= j:
                    stack.append((lo, j, depth - 1))
            else:
                if lo <= j:
                    stack.append((lo, j, depth - 1))
                if j + 1 <= hi:
                    stack.append((j + 1, hi, depth - 1))


# @register("Median-of-Three Optimized Intro Sort 2", "O(n log n)")
def mdt_intro_sort_2(self):
    import math
    import heapq
    import time

    INSERTION_SORT_THRESHOLD = 16
    DUPLICATE_FRAC_THRESHOLD = 0.1

    arr = self.arr

    def draw_indices(*indices, color=(255, 0, 0)):
        self.draw({i: color for i in indices})
        time.sleep(self.delay)

    def insertion_sort(lo, hi):
        for i in range(lo + 1, hi + 1):
            key = arr[i]
            j = i - 1
            while j >= lo and arr[j] > key:
                self.comparisons += 1
                arr[j + 1] = arr[j]
                self.writes += 1
                draw_indices(j, j + 1)
                j -= 1
            arr[j + 1] = key
            self.writes += 1
            draw_indices(j + 1)

    def heapsort(lo, hi):
        temp = arr[lo:hi + 1]
        heapq.heapify(temp)
        for i in range(lo, hi + 1):
            arr[i] = heapq.heappop(temp)
            self.writes += 1
            draw_indices(i)

    def choose_pivot_index(lo, hi):
        mid = (lo + hi) // 2
        a, b, c = lo, mid, hi
        if arr[a] > arr[b]:
            a, b = b, a
        if arr[b] > arr[c]:
            b, c = c, b
        if arr[a] > arr[b]:
            a, b = b, a
        return b

    def hoare_three_way_inplace(lo, hi, pivot_val):
        lt, i, gt = lo, lo, hi
        while i <= gt:
            draw_indices(i, lt, gt, color=(0, 128, 255))
            if arr[i] < pivot_val:
                arr[lt], arr[i] = arr[i], arr[lt]
                self.swaps += 1
                self.writes += 2
                lt += 1
                i += 1
            elif arr[i] > pivot_val:
                arr[i], arr[gt] = arr[gt], arr[i]
                self.swaps += 1
                self.writes += 2
                gt -= 1
            else:
                i += 1
            self.comparisons += 1
        return lt, gt + 1

    def stable_three_way_partition(lo, hi, pivot_val):
        less, equal, greater = [], [], []
        for i in range(lo, hi + 1):
            if arr[i] < pivot_val:
                less.append(arr[i])
            elif arr[i] > pivot_val:
                greater.append(arr[i])
            else:
                equal.append(arr[i])
            draw_indices(i)
            self.comparisons += 1
        arr[lo:hi + 1] = less + equal + greater
        self.writes += (hi - lo + 1)
        lt_end = lo + len(less)
        gt_start = lt_end + len(equal)
        return lt_end, gt_start

    def introsort():
        n = len(arr)
        max_depth = 2 * math.floor(math.log2(n)) if n > 0 else 0
        stack = [(0, n - 1, max_depth)]
        while stack and self.sorting:
            lo, hi, depth = stack.pop()
            while lo < hi and self.sorting:
                size = hi - lo + 1
                if size <= INSERTION_SORT_THRESHOLD:
                    insertion_sort(lo, hi)
                    break
                if depth == 0:
                    heapsort(lo, hi)
                    break

                sample = arr[lo:hi + 1]
                dup_frac = 1 - (len(set(sample)) / size)

                piv_idx = choose_pivot_index(lo, hi)
                pivot_val = arr[piv_idx]
                draw_indices(piv_idx, color=(171, 30, 147))

                if dup_frac >= DUPLICATE_FRAC_THRESHOLD:
                    if getattr(introsort, "require_stable", False):
                        lt_end, gt_start = stable_three_way_partition(lo, hi, pivot_val)
                    else:
                        lt_end, gt_start = hoare_three_way_inplace(lo, hi, pivot_val)
                else:
                    lt_end, gt_start = hoare_three_way_inplace(lo, hi, pivot_val)

                left_sz = lt_end - lo
                right_sz = hi - gt_start + 1

                if left_sz < right_sz:
                    if gt_start <= hi:
                        stack.append((gt_start, hi, depth - 1))
                    hi = lt_end - 1
                    depth -= 1
                else:
                    if lo <= lt_end - 1:
                        stack.append((lo, lt_end - 1, depth - 1))
                    lo = gt_start
                    depth -= 1

    introsort()


@register("Dual-Pivot Quick Sort", "O(n log n)")
def dual_pivot(self):
    def swap_and_animate(i, j):
        if not self.sorting:
            return
        self.draw({i: (255, 0, 0), j: (255, 0, 0)})
        time.sleep(self.delay)
        self.arr[i], self.arr[j] = self.arr[j], self.arr[i]
        self.swaps += 1
        self.writes += 2
        self.draw({i: (0, 255, 0), j: (0, 255, 0)})
        time.sleep(self.delay)

    def sort(left, right):
        if not self.sorting or right <= left:
            return

        # garante p ≤ q
        if self.arr[left] > self.arr[right]:
            swap_and_animate(left, right)

        p = self.arr[left]
        q = self.arr[right]
        self.draw({left: (171, 30, 147)})
        self.draw({right: (171, 30, 147)})

        # ponteiros
        l, g = left + 1, right - 1
        k = l

        while k <= g and self.sorting:
            self.comparisons += 1
            if self.arr[k] < p:
                swap_and_animate(k, l)
                l += 1
            elif self.arr[k] >= q:
                # move g até encontrar elemento ≤ q
                while k < g and self.arr[g] > q:
                    if not self.sorting:
                        return
                    self.comparisons += 1
                    g -= 1
                if not self.sorting:
                    return
                swap_and_animate(k, g)
                g -= 1
                if self.arr[k] < p:
                    swap_and_animate(k, l)
                    l += 1
            k += 1

        # coloca pivôs nas posições corretas
        l -= 1
        g += 1
        swap_and_animate(left, l)
        swap_and_animate(right, g)

        # recursão nas três partições
        sort(left, l - 1)
        sort(l + 1, g - 1)
        sort(g + 1, right)

    sort(0, len(self.arr) - 1)


@register("Pattern Defeating Quick Sort", "≈O(n log n)")
def pdq_sort(self):
    import time

    def insertion_sort(lo, hi):
        for i in range(lo + 1, hi):
            if not self.sorting:
                return
            tmp = self.arr[i]
            j = i
            while j > lo and tmp < self.arr[j - 1]:
                if not self.sorting:
                    return
                self.comparisons += 1
                self.arr[j] = self.arr[j - 1]
                self.writes += 1
                self.draw({j: (255, 0, 0), j - 1: (0, 255, 0)})
                time.sleep(self.delay)
                j -= 1
            self.arr[j] = tmp
            self.writes += 1

    def median3(a, b, c):
        A = self.arr
        if A[a] < A[b]:
            return b if A[b] < A[c] else (c if A[a] < A[c] else a)
        else:
            return a if A[a] < A[c] else (c if A[b] < A[c] else b)

    def swap_and_animate(i, j):
        if not self.sorting:
            return
        self.draw({i: (255, 0, 0), j: (255, 0, 0)})
        time.sleep(self.delay)
        self.arr[i], self.arr[j] = self.arr[j], self.arr[i]
        self.swaps += 1
        self.writes += 2
        self.draw({i: (0, 255, 0), j: (0, 255, 0)})
        time.sleep(self.delay)

    def _quick(lo, hi):
        if not self.sorting:
            return
        callback = (
            len(self.arr) // 20 if len(self.arr) > 20 else max(1, len(self.arr) // 3)
        )
        if hi - lo < callback:
            insertion_sort(lo, hi)
            return
        m = median3(lo, lo + (hi - lo) // 2, hi - 1)
        swap_and_animate(lo, m)
        pivot = self.arr[lo]
        self.draw({lo: (171, 30, 147)})
        i, j = lo + 1, hi - 1
        while True and self.sorting:
            while i <= j and self.arr[i] < pivot:
                self.comparisons += 1
                i += 1
            while i <= j and self.arr[j] > pivot:
                self.comparisons += 1
                j -= 1
            if i > j:
                break
            swap_and_animate(i, j)
            i += 1
            j -= 1
        swap_and_animate(lo, j)
        _quick(lo, j)
        _quick(j + 1, hi)

    _quick(0, len(self.arr))


@register("Heap Sort", "O(n log n)")
def heap_sort(self):
    def swap_and_animate(i, j):
        if not self.sorting:
            return
        self.draw({i: (255, 0, 0), j: (255, 0, 0)})
        time.sleep(self.delay)
        self.arr[i], self.arr[j] = self.arr[j], self.arr[i]
        self.swaps += 1
        self.writes += 2
        self.draw({i: (0, 255, 0), j: (0, 255, 0)})
        time.sleep(self.delay)

    def heapify(n, i):
        largest = i
        l = 2 * i + 1
        r = 2 * i + 2
        if l < n:
            self.comparisons += 1
            if self.arr[l] > self.arr[largest]:
                largest = l
        if r < n:
            self.comparisons += 1
            if self.arr[r] > self.arr[largest]:
                largest = r
        if largest != i:
            swap_and_animate(i, largest)
            heapify(n, largest)

    n = len(self.arr)
    # build max heap
    for i in range(n // 2 - 1, -1, -1):
        if not self.sorting:
            return
        heapify(n, i)
    # extract elements
    for i in range(n - 1, 0, -1):
        if not self.sorting:
            return
        swap_and_animate(0, i)
        heapify(i, 0)


@register(f"Shell Sort (shrink factor: {2.25})", "≈O(n^(3/2))")
def shell(self):
    n = len(self.arr)
    gaps = [1]
    k = 1
    while True:
        gap = int(n / 2.25**k)
        if gap < 1:
            break
        gaps.append(gap)
        k += 1
    # garante unicidade e ordena decrescente
    gaps = sorted(set(gaps), reverse=True)

    # Executa o Shell Sort usando gaps de Lee
    for gap in gaps:
        if not self.sorting:
            return
        for i in range(gap, n):
            if not self.sorting:
                return
            temp = self.arr[i]
            j = i
            while j >= gap and self.arr[j - gap] > temp:
                if not self.sorting:
                    return
                self.comparisons += 1
                self.arr[j] = self.arr[j - gap]
                self.writes += 1
                self.draw({j: (255, 0, 0), j - gap: (0, 255, 0)})
                time.sleep(self.delay)
                j -= gap
            self.arr[j] = temp
            self.writes += 1
            self.draw({j: (0, 0, 255)})
            time.sleep(self.delay)


@register(f"Shell Sort (Powers of two)", "≈O(n^(3/2))")
def shell_p2(self):
    n = len(self.arr)
    gaps = []
    k = 1
    while True:
        gap = int(n / 2**k)
        if gap < 1:
            break
        gaps.append(gap)
        k += 1
    # garante unicidade e ordena decrescente
    gaps = sorted(set(gaps), reverse=True)

    # Executa o Shell Sort usando gaps de Lee
    for gap in gaps:
        if not self.sorting:
            return
        for i in range(gap, n):
            if not self.sorting:
                return
            temp = self.arr[i]
            j = i
            while j >= gap and self.arr[j - gap] > temp:
                if not self.sorting:
                    return
                self.comparisons += 1
                self.arr[j] = self.arr[j - gap]
                self.writes += 1
                self.draw({j: (255, 0, 0), j - gap: (0, 255, 0)})
                time.sleep(self.delay)
                j -= gap
            self.arr[j] = temp
            self.writes += 1
            self.draw({j: (0, 0, 255)})
            time.sleep(self.delay)


@register("Shell Sort (3-smooth)", "≈O(n^(3/2))")
def shell_3Smooth(self):
    n = len(self.arr)
    # Gera a sequência de Pratt (2^i * 3^j) menor que n
    gaps = set()
    # Itera potências de 2
    p2 = 1
    while p2 < n:
        p3 = p2
        # Para cada potência de 2, multiplica por potências de 3
        while p3 < n:
            gaps.add(p3)
            p3 *= 3
        p2 *= 2
    # Ordena em ordem decrescente
    gaps = sorted(gaps, reverse=True)

    # Executa o Shell Sort usando gaps de Pratt
    for gap in gaps:
        if not self.sorting:
            return
        # Inserção modificada para o gap atual
        for i in range(gap, n):
            if not self.sorting:
                return
            temp = self.arr[i]
            j = i
            # desloca elementos maiores que temp para frente
            while j >= gap and self.arr[j - gap] > temp:
                if not self.sorting:
                    return
                self.comparisons += 1
                self.arr[j] = self.arr[j - gap]
                self.writes += 1
                # destaque gráfico para comparação/atribuição
                self.draw({j: (255, 0, 0), j - gap: (0, 255, 0)})
                time.sleep(self.delay)
                j -= gap
            # posiciona o elemento temp
            self.arr[j] = temp
            self.writes += 1
            self.draw({j: (0, 0, 255)})
            time.sleep(self.delay)


@register("Shell Sort (Powers of 2 plus 1)", "≈O(n^(3/2))")
def shell_p2p1(self):
    import math

    n = len(self.arr)
    gaps = []
    k = 1
    while True:
        gap = int(n / (2**k + 1))
        if gap < 1:
            break
        gaps.append(gap)
        k += 1
    # garante unicidade e ordena decrescente
    gaps = sorted(set(gaps), reverse=True)

    # Executa o Shell Sort usando gaps de Lee
    for gap in gaps:
        if not self.sorting:
            return
        for i in range(gap, n):
            if not self.sorting:
                return
            temp = self.arr[i]
            j = i
            while j >= gap and self.arr[j - gap] > temp:
                if not self.sorting:
                    return
                self.comparisons += 1
                self.arr[j] = self.arr[j - gap]
                self.writes += 1
                self.draw({j: (255, 0, 0), j - gap: (0, 255, 0)})
                time.sleep(self.delay)
                j -= gap
            self.arr[j] = temp
            self.writes += 1
            self.draw({j: (0, 0, 255)})
            time.sleep(self.delay)


@register("Shell Sort (Powers of 2 minus 1)", "≈O(n^(3/2))")
def shell_p2m1(self):
    import math

    n = len(self.arr)
    gaps = []
    k = 1
    while True:
        gap = int(n / (2**k - 1))
        if gap < 1:
            break
        gaps.append(gap)
        k += 1
    # garante unicidade e ordena decrescente
    gaps = sorted(set(gaps), reverse=True)

    # Executa o Shell Sort usando gaps de Lee
    for gap in gaps:
        if not self.sorting:
            return
        for i in range(gap, n):
            if not self.sorting:
                return
            temp = self.arr[i]
            j = i
            while j >= gap and self.arr[j - gap] > temp:
                if not self.sorting:
                    return
                self.comparisons += 1
                self.arr[j] = self.arr[j - gap]
                self.writes += 1
                self.draw({j: (255, 0, 0), j - gap: (0, 255, 0)})
                time.sleep(self.delay)
                j -= gap
            self.arr[j] = temp
            self.writes += 1
            self.draw({j: (0, 0, 255)})
            time.sleep(self.delay)


@register("Shell Sort (Sedgewick gaps)", "≈O(n^(3/2))")
def shell_sedgewick(self):
    n = len(self.arr)
    gaps = []
    k = 1
    while True:
        gap = int(n / (4**k + 3 * 2 ** (k - 1) - 1))
        if gap < 1:
            if 1 not in gaps:
                gaps.append(1)
            break
        gaps.append(gap)
        k += 1
    # garante unicidade e ordena decrescente
    gaps = sorted(set(gaps), reverse=True)

    # Executa o Shell Sort usando gaps de Lee
    for gap in gaps:
        if not self.sorting:
            return
        for i in range(gap, n):
            if not self.sorting:
                return
            temp = self.arr[i]
            j = i
            while j >= gap and self.arr[j - gap] > temp:
                if not self.sorting:
                    return
                self.comparisons += 1
                self.arr[j] = self.arr[j - gap]
                self.writes += 1
                self.draw({j: (255, 0, 0), j - gap: (0, 255, 0)})
                time.sleep(self.delay)
                j -= gap
            self.arr[j] = temp
            self.writes += 1
            self.draw({j: (0, 0, 255)})
            time.sleep(self.delay)


@register("Shell Sort (Ciura gaps)", "≈O(n^(3/2))")
def shell_ciura(self):
    import math

    n = len(self.arr)
    gaps = [1, 4, 10, 23, 57, 132, 301, 701, 1750]

    # Extend, if the last gap is smaller than the number of elements
    k = n
    while gaps[-1] < n:
        gap = math.floor(2.25 * gaps[k - 1])
        gaps.append(gap)
        k += 1

    # garante unicidade e ordena decrescente
    gaps = sorted(gaps, reverse=True)

    # Executa o Shell Sort usando gaps de Lee
    for gap in gaps:
        if not self.sorting:
            return
        for i in range(gap, n):
            if not self.sorting:
                return
            temp = self.arr[i]
            j = i
            while j >= gap and self.arr[j - gap] > temp:
                if not self.sorting:
                    return
                self.comparisons += 1
                self.arr[j] = self.arr[j - gap]
                self.writes += 1
                self.draw({j: (255, 0, 0), j - gap: (0, 255, 0)})
                time.sleep(self.delay)
                j -= gap
            self.arr[j] = temp
            self.writes += 1
            self.draw({j: (0, 0, 255)})
            time.sleep(self.delay)


@register("Shell Sort (Lee 2021 sequence)", "≈O(n^(3/2))")
def shell_2021(self):
    import math

    n = len(self.arr)
    gamma = 2.243609061420001
    gaps = [1]
    k = 1
    while True:
        gap = int(n / math.ceil((gamma**k - 1) / (gamma - 1)))
        if gap < 1:
            break
        gaps.append(gap)
        k += 1
    # garante unicidade e ordena decrescente
    gaps = sorted(set(gaps), reverse=True)

    # Executa o Shell Sort usando gaps de Lee
    for gap in gaps:
        if not self.sorting:
            return
        for i in range(gap, n):
            if not self.sorting:
                return
            temp = self.arr[i]
            j = i
            while j >= gap and self.arr[j - gap] > temp:
                if not self.sorting:
                    return
                self.comparisons += 1
                self.arr[j] = self.arr[j - gap]
                self.writes += 1
                self.draw({j: (255, 0, 0), j - gap: (0, 255, 0)})
                time.sleep(self.delay)
                j -= gap
            self.arr[j] = temp
            self.writes += 1
            self.draw({j: (0, 255, 0)})
            time.sleep(self.delay)


@register("Shell Sort (Tokuda 1992 sequence)", "≈O(n^(3/2))")
def shell_1992(self):
    import math

    n = len(self.arr)
    gaps = [1]
    k = 1
    while True:
        gap = int(n / math.ceil(((9 / 4) ** k - 1) / ((9 / 4) - 1)))
        if gap < 1:
            break
        gaps.append(gap)
        k += 1
    # garante unicidade e ordena decrescente
    gaps = sorted(set(gaps), reverse=True)

    # Executa o Shell Sort usando gaps de Lee
    for gap in gaps:
        if not self.sorting:
            return
        for i in range(gap, n):
            if not self.sorting:
                return
            temp = self.arr[i]
            j = i
            while j >= gap and self.arr[j - gap] > temp:
                if not self.sorting:
                    return
                self.comparisons += 1
                self.arr[j] = self.arr[j - gap]
                self.writes += 1
                self.draw({j: (255, 0, 0), j - gap: (0, 255, 0)})
                time.sleep(self.delay)
                j -= gap
            self.arr[j] = temp
            self.writes += 1
            self.draw({j: (0, 0, 255)})
            time.sleep(self.delay)


@register("Shell Sort (Skean, Ehrenborg, Jaromczyk 2023 sequence)", "≈O(n^(3/2))")
def shell_2023(self):
    import math

    n = len(self.arr)
    if n <= 1:
        return
    gaps = [1]
    k = 1
    while True:
        # compute denominator, protect against floor becoming 0
        denom = math.floor(4.0816 * (8.5714 ** (k / 2.2449)))
        if denom <= 0:
            break
        gap = int(n / denom)
        if gap < 1:
            break
        gaps.append(gap)
        k += 1
    # ensure uniqueness and sort descending
    gaps = sorted(set(gaps), reverse=True)

    # execute Shell Sort using computed gaps
    for gap in gaps:
        if not self.sorting:
            return
        for i in range(gap, n):
            if not self.sorting:
                return
            temp = self.arr[i]
            j = i
            # count the comparisons: compare inside the while
            while j >= gap:
                if not self.sorting:
                    return
                self.comparisons += 1
                if self.arr[j - gap] > temp:
                    self.arr[j] = self.arr[j - gap]
                    self.writes += 1
                    self.draw({j: (255, 0, 0), j - gap: (0, 255, 0)})
                    time.sleep(self.delay)
                    j -= gap
                else:
                    break
            self.arr[j] = temp
            self.writes += 1
            self.draw({j: (0, 0, 255)})
            time.sleep(self.delay)


@register(f"Comb Sort (Shrink Factor: {1.3})", "≈O(n²/2^p)")
def comb(self):
    n = len(self.arr)
    gap = n
    shrink = 1.3
    
    gaps = []
    k = 1
    while True:
        gap = int(n / (shrink**k))
        if gap < 1:
            break
        gaps.append(gap)
        k += 1
    
    sorted(set(gaps),reverse=True)
    
    sorted_ = False
    while not sorted_ and self.sorting:
        for gap in gaps:
            if gap <= 1:
                gap = 1
                sorted_ = True
            i = 0
            while i + gap < n and self.sorting:
                if not self.sorting:
                    return
                self.comparisons += 1
                self.draw({i: (255, 0, 0), i + gap: (0, 255, 0)})
                time.sleep(self.delay)
                if self.arr[i] > self.arr[i + gap]:
                    # swap manual
                    self.draw({i: (255, 0, 0), i + gap: (255, 0, 0)})
                    time.sleep(self.delay)
                    self.arr[i], self.arr[i + gap] = self.arr[i + gap], self.arr[i]
                    self.swaps += 1
                    self.writes += 2
                    sorted_ = False
                    self.draw({i: (0, 255, 0), i + gap: (0, 255, 0)})
                    time.sleep(self.delay)
                i += 1


@register(f"Comb/Insertion Sort (shrink Factor: {1.3})", "≈O(n²/2^p)")
def comb_insertion(self):
    n = len(self.arr)
    gap = n
    shrink = 1.3
    gaps = []
    k = 1
    while True:
        gap = int(n / (shrink**k))
        if gap < 1:
            break
        gaps.append(gap)
        k += 1
    
    sorted(set(gaps),reverse=True)
    while self.sorting:
        # Update gap value for a next comb
        for gap in gaps:
            if gap <= 1:
                # Switch to insertion sort when gap is 1
                # Insertion sort implementation using adjacent swaps
                for i in range(1, n):
                    if not self.sorting:
                        return
                    j = i
                    # Compare and swap down the sorted portion
                    while j > 0 and self.sorting:
                        self.comparisons += 1
                        self.draw({j - 1: (171, 30, 147), j: (171, 30, 147)})
                        time.sleep(self.delay)
                        if self.arr[j] < self.arr[j - 1]:
                            # swap manual
                            self.draw({j: (255, 0, 0), j - 1: (255, 0, 0)})
                            time.sleep(self.delay)
                            self.arr[j], self.arr[j - 1] = self.arr[j - 1], self.arr[j]
                            self.swaps += 1
                            self.writes += 2
                            j -= 1
                            self.draw({j: (0, 255, 0), j + 1: (0, 255, 0)})
                            time.sleep(self.delay)
                        else:
                            break
                return

            # Standard comb sort step for this gap
            i = 0
            swapped = False
            while i + gap < n and self.sorting:
                if not self.sorting:
                    return
                self.comparisons += 1
                self.draw({i: (255, 0, 0), i + gap: (0, 255, 0)})
                time.sleep(self.delay)
                if self.arr[i] > self.arr[i + gap]:
                    # swap manual
                    self.draw({i: (255, 0, 0), i + gap: (255, 0, 0)})
                    time.sleep(self.delay)
                    self.arr[i], self.arr[i + gap] = self.arr[i + gap], self.arr[i]
                    self.swaps += 1
                    self.writes += 2
                    swapped = True
                    self.draw({i: (0, 255, 0), i + gap: (0, 255, 0)})
                    time.sleep(self.delay)
                i += 1
            # If no swaps and gap > 1, continue reducing gap
            if not swapped:
                continue


@register(
    f"Comb/Insertion Sort (shrink Factor: {1.3}) (Insertion at gap n/100 or less, or 1)",
    "≈O(n²/2^p)",
)
def comb_insertion_set_gap(self):
    n = len(self.arr)
    gap = n
    shrink = 1.3

    gaps = []
    k = 1
    while True:
        gap = int(n / (shrink**k))
        if gap < 1:
            break
        gaps.append(gap)
        k += 1
    
    sorted(set(gaps),reverse=True)

    while self.sorting:
        # Update gap value for a next comb
        for gap in gaps:
            if gap <= n // 100 or gap == 1:
                # Switch to insertion sort when gap is 1
                # Insertion sort implementation using adjacent swaps
                for i in range(1, n):
                    if not self.sorting:
                        return
                    j = i
                    # Compare and swap down the sorted portion
                    while j > 0 and self.sorting:
                        self.comparisons += 1
                        self.draw({j - 1: (171, 30, 147), j: (171, 30, 147)})
                        time.sleep(self.delay)
                        if self.arr[j] < self.arr[j - 1]:
                            # swap manual
                            self.draw({j: (255, 0, 0), j - 1: (255, 0, 0)})
                            time.sleep(self.delay)
                            self.arr[j], self.arr[j - 1] = self.arr[j - 1], self.arr[j]
                            self.swaps += 1
                            self.writes += 2
                            j -= 1
                            self.draw({j: (0, 255, 0), j + 1: (0, 255, 0)})
                            time.sleep(self.delay)
                        else:
                            break
                return

            # Standard comb sort step for this gap
            i = 0
            swapped = False
            while i + gap < n and self.sorting:
                if not self.sorting:
                    return
                self.comparisons += 1
                self.draw({i: (255, 0, 0), i + gap: (0, 255, 0)})
                time.sleep(self.delay)
                if self.arr[i] > self.arr[i + gap]:
                    # swap manual
                    self.draw({i: (255, 0, 0), i + gap: (255, 0, 0)})
                    time.sleep(self.delay)
                    self.arr[i], self.arr[i + gap] = self.arr[i + gap], self.arr[i]
                    self.swaps += 1
                    self.writes += 2
                    swapped = True
                    self.draw({i: (0, 255, 0), i + gap: (0, 255, 0)})
                    time.sleep(self.delay)
                i += 1
            # If no swaps and gap > 1, continue reducing gap
            if not swapped:
                continue


@register("Counting Sort", "O(n + k)")
def counting(self):
    n = len(self.arr)
    if n == 0:
        return

    # 0) encontra o máximo (contando comparações)
    mx = self.arr[0]
    for i in range(1, n):
        if not self.sorting:
            return
        self.comparisons += 1
        if self.arr[i] > mx:
            mx = self.arr[i]

    # 1) Construir histograma (estrutura auxiliar)
    histogram = [0] * (mx + 1)
    self.auxWrites += len(histogram)  # alocação/initialização do bucket
    for v in self.arr:
        if not self.sorting:
            return
        histogram[v] += 1
        self.auxWrites += 1  # incremento no bucket

    # 2) Prefix sums (cumulative counts) — modificações no histograma = auxWrites
    for i in range(1, len(histogram)):
        if not self.sorting:
            return
        histogram[i] += histogram[i - 1]
        self.auxWrites += 1

    # 3) Construir saída de trás para frente (estável) — output é auxiliar
    output = [0] * n
    self.auxWrites += n  # alocação do output
    for i in range(n - 1, -1, -1):
        if not self.sorting:
            return
        v = self.arr[i]
        histogram[v] -= 1
        self.auxWrites += 1  # atualização do histograma
        pos = histogram[v]
        output[pos] = v
        self.auxWrites += 1  # escrita em output

    # 4) Copiar de volta para self.arr com animação (escritas na array principal)
    for i, v in enumerate(output):
        if not self.sorting:
            return
        self.arr[i] = v
        self.writes += 1
        # destaca o lugar em que estamos escrevendo
        self.draw({i: (0, 255, 0)})
        time.sleep(self.delay)


@register("Radix LSD Sort (Base 4)", "O(d·n)")
def radix_lsd_sort_4(self):
    RADIX = 4
    n = len(self.arr)
    if n <= 1:
        return

    # número de dígitos (pmax) — encontra max contando comparações
    maxv = self.arr[0]
    for i in range(1, n):
        if not self.sorting:
            return
        self.comparisons += 1
        if self.arr[i] > maxv:
            maxv = self.arr[i]
    pmax = int(math.ceil(math.log(maxv + 1, RADIX)))

    for p in range(pmax):
        if not self.sorting:
            return

        base = RADIX ** p

        # 1) Conta quantos valores em cada dígito
        count = [0] * RADIX
        self.auxWrites += RADIX  # alocação do vetor de contagem
        copy = list(self.arr)  # snapshot estável
        self.auxWrites += len(copy)  # snapshot como aux
        for x in copy:
            if not self.sorting:
                return
            self.comparisons += 1
            d = (x // base) % RADIX
            count[d] += 1
            self.auxWrites += 1  # incremento no bucket

        # 2) Prefix sum exclusivo em bkt de tamanho RADIX+1
        bkt = [0] * (RADIX + 1)
        self.auxWrites += RADIX + 1
        for i in range(RADIX):
            if not self.sorting:
                return
            bkt[i + 1] = bkt[i] + count[i]
            self.auxWrites += 1

        # 3) Marca limites de baldes (visual)
        for i in range(RADIX):
            idx = bkt[i]
            if idx < n:
                self.draw({idx: (0, 255, 0)})
                time.sleep(self.delay)

        # 4) Redistribui de volta (estável)
        for x in copy:
            if not self.sorting:
                return
            d = (x // base) % RADIX
            pos = bkt[d]
            self.arr[pos] = x
            self.writes += 1
            self.draw({pos: (255, 0, 0)})
            time.sleep(self.delay)
            bkt[d] += 1
            self.auxWrites += 1  # atualização de bkt


@register("Radix LSD Sort (Base n/10)", "O(d·n)")
def radix_lsd_sort_10nth(self):
    n = len(self.arr)
    RADIX = n // 10 if n > 10 else 2
    if n <= 1:
        return

    # número de dígitos (pmax)
    maxv = self.arr[0]
    for i in range(1, n):
        if not self.sorting:
            return
        self.comparisons += 1
        if self.arr[i] > maxv:
            maxv = self.arr[i]
    pmax = int(math.ceil(math.log(maxv + 1, RADIX)))

    for p in range(pmax):
        if not self.sorting:
            return

        base = RADIX**p

        # 1) Conta quantos valores em cada dígito
        count = [0] * RADIX
        self.auxWrites += RADIX
        copy = list(self.arr)  # snapshot estável
        self.auxWrites += len(copy)
        for x in copy:
            if not self.sorting:
                return
            self.comparisons += 1
            d = (x // base) % RADIX
            count[d] += 1
            self.auxWrites += 1

        # 2) Prefix sum exclusivo em bkt de tamanho RADIX+1
        bkt = [0] * (RADIX + 1)
        self.auxWrites += RADIX + 1
        for i in range(RADIX):
            if not self.sorting:
                return
            bkt[i + 1] = bkt[i] + count[i]
            self.auxWrites += 1

        # 3) Marca limites de baldes
        for i in range(RADIX):
            idx = bkt[i]
            if idx < n:
                self.draw({idx: (0, 255, 0)})
                time.sleep(self.delay)

        # 4) Redistribui de volta (estável)
        for x in copy:
            if not self.sorting:
                return
            d = (x // base) % RADIX
            pos = bkt[d]
            self.arr[pos] = x
            self.writes += 1
            self.draw({pos: (255, 0, 0)})
            time.sleep(self.delay)
            bkt[d] += 1
            self.auxWrites += 1


@register("Radix MSD Sort (Base 4)", "O(d·n)")
def radix_msd_sort_4(self):
    n = len(self.arr)
    RADIX = 4
    if n <= 1:
        return

    maxv = self.arr[0]
    for i in range(1, n):
        if not self.sorting:
            return
        self.comparisons += 1
        if self.arr[i] > maxv:
            maxv = self.arr[i]
    pmax = int(math.floor(math.log(maxv + 1, RADIX)))

    def sort_range(lo, hi, depth):
        base = RADIX ** (pmax - depth)

        # 1) Conta quantos em cada dígito
        count = [0] * RADIX
        self.auxWrites += RADIX
        for i in range(lo, hi):
            if not self.sorting:
                return
            self.comparisons += 1
            d = (self.arr[i] // base) % RADIX
            count[d] += 1
            self.auxWrites += 1

        # 2) Prefix-sum inclusivo
        bkt = list(itertools.accumulate(count))
        self.auxWrites += len(bkt)

        # 3) Desenha fronteiras de balde
        for r, b in enumerate(bkt):
            if b > 0:
                idx = lo + b - 1
                self.draw({idx: (0, 255, 0)})
                time.sleep(self.delay)

        # 4) Reordena in-place via ciclos
        i = 0
        while i < hi - lo:
            if not self.sorting:
                return
            cur = self.arr[lo + i]
            d = (cur // base) % RADIX
            bkt[d] -= 1
            self.auxWrites += 1
            j = bkt[d]
            if j > i:
                self.animate_swap(lo + i, lo + j)
                # conta a troca/atribuições realizadas pela animação
                self.swaps += 1
                self.writes += 2
                # não incrementa i: novo elemento em lo+i ainda precisa ser classificado
            else:
                i += count[d]

        # 5) Recurse em cada bucket
        if depth < pmax:
            start = lo
            for r in range(RADIX):
                cnt = count[r]
                if cnt > 1:
                    sort_range(start, start + cnt, depth + 1)
                start += cnt

    sort_range(0, n, 0)


@register("Radix MSD Sort (Base n/10)", "O(d·n)")
def radix_msd_sort_10th(self):
    n = len(self.arr)
    RADIX = n // 10 if n > 10 else 2
    if n <= 1:
        return

    maxv = self.arr[0]
    for i in range(1, n):
        if not self.sorting:
            return
        self.comparisons += 1
        if self.arr[i] > maxv:
            maxv = self.arr[i]
    pmax = int(math.floor(math.log(maxv + 1, RADIX)))

    def sort_range(lo, hi, depth):
        base = RADIX ** (pmax - depth)

        # 1) Conta quantos em cada dígito
        count = [0] * RADIX
        self.auxWrites += RADIX
        for i in range(lo, hi):
            if not self.sorting:
                return
            self.comparisons += 1
            d = (self.arr[i] // base) % RADIX
            count[d] += 1
            self.auxWrites += 1

        # 2) Prefix-sum inclusivo
        bkt = list(itertools.accumulate(count))
        self.auxWrites += len(bkt)

        # 3) Desenha fronteiras de balde
        for r, b in enumerate(bkt):
            if b > 0:
                idx = lo + b - 1
                self.draw({idx: (0, 255, 0)})
                time.sleep(self.delay)

        # 4) Reordena in-place via ciclos
        i = 0
        while i < hi - lo:
            if not self.sorting:
                return
            cur = self.arr[lo + i]
            d = (cur // base) % RADIX
            bkt[d] -= 1
            self.auxWrites += 1
            j = bkt[d]
            if j > i:
                self.animate_swap(lo + i, lo + j)
                self.swaps += 1
                self.writes += 2
            else:
                i += count[d]

        # 5) Recurse em cada bucket
        if depth < pmax:
            start = lo
            for r in range(RADIX):
                cnt = count[r]
                if cnt > 1:
                    sort_range(start, start + cnt, depth + 1)
                start += cnt

    sort_range(0, n, 0)


@register("Cycle Sort", "O(n²)")
def cycle_sort(self):
    n = len(self.arr)
    if n <= 1:
        return

    for cycle_start in range(n - 1):
        if not self.sorting:
            return

        # 1) determina onde arr[cycle_start] deve ir
        item = self.arr[cycle_start]
        pos = cycle_start
        for i in range(cycle_start + 1, n):
            if not self.sorting:
                return
            self.comparisons += 1
            if self.arr[i] < item:
                pos += 1

        # se já está na posição correta, pula
        if pos == cycle_start:
            continue

        # pula duplicados
        while pos < n and self.arr[pos] == item:
            pos += 1

        # 2) gira o ciclo
        while pos != cycle_start:
            if not self.sorting:
                return
            self.draw({cycle_start: (255, 0, 0), pos: (255, 0, 0)})
            time.sleep(self.delay)

            # efetua swap lógico entre item e arr[pos]
            self.arr[pos], item = item, self.arr[pos]
            self.swaps += 1
            self.writes += 1  # escrita em arr[pos]

            self.draw({pos: (0, 255, 0)})
            time.sleep(self.delay)

            # recalcula destino para o novo item
            pos = cycle_start
            for i in range(cycle_start + 1, n):
                if not self.sorting:
                    return
                self.comparisons += 1
                if self.arr[i] < item:
                    pos += 1
            while pos < n and self.arr[pos] == item:
                pos += 1

        # 3) coloca o último item de volta em cycle_start
        if not self.sorting:
            return
        self.arr[cycle_start] = item
        self.writes += 1
        self.draw({cycle_start: (0, 255, 0)})
        time.sleep(self.delay)


@register("Gnome Sort", "O(n²)")
def gnome(self):
    n = len(self.arr)

    index = 0
    while index < n and self.sorting:
        if index == 0:
            index += 1
        else:
            if not self.sorting:
                return
            self.comparisons += 1
            if self.arr[index] >= self.arr[index - 1]:
                index += 1
            else:
                self.animate_swap(index, index - 1)
                self.swaps += 1
                self.writes += 2
                index -= 1
                

@register("Binary Gnome Sort", "O(n²)")
def binary_gnome(self):
    n = len(self.arr)

    def binary_search(val, start, end):
        while start < end:
            if not self.sorting:
                return start
            mid = (start + end) // 2
            self.comparisons += 1
            self.draw({mid: (255, 0, 0), end: (0, 255, 0)})
            time.sleep(self.delay)
            if val < self.arr[mid]:
                end = mid
            else:
                start = mid + 1
        return start
    index = 0
    while index < n and self.sorting:
        if index == 0:
            index += 1
        else:
            if not self.sorting:
                return
            self.comparisons += 1
            if self.arr[index] >= self.arr[index - 1]:
                index += 1
            else:
                # encontra a posição correta via busca binária
                pos = binary_search(self.arr[index], 0, index)
                # move o elemento para a posição correta (via swaps animados)
                while index > pos and self.sorting:
                    self.animate_swap(index, index - 1)
                    self.swaps += 1
                    self.writes += 2
                    index -= 1
                index += 1


@register("Pancake Sort", "O(n²)")
def pancake(self):
    def flip(k):
        i = 0
        while i < k:
            if not self.sorting:
                return
            self.animate_swap(i, k)
            self.swaps += 1
            self.writes += 2
            i += 1
            k -= 1

    n = len(self.arr)
    curr_size = n
    while curr_size > 1 and self.sorting:
        # encontra o maior no prefixo [0..curr_size-1]
        max_i = 0
        for i in range(curr_size):
            if not self.sorting:
                return
            time.sleep(self.delay)
            self.draw({i: (255, 0, 0), max_i: (255, 255, 0)})
            self.comparisons += 1
            if self.arr[i] > self.arr[max_i]:
                max_i = i
        # leva ao topo se não estiver lá
        if max_i != curr_size - 1:
            flip(max_i)
            flip(curr_size - 1)
        curr_size -= 1
        

@register("Optimized Pancake Sort", "O(n²)")
def optimized_pancake(self):
    """
    Versão em-place do algoritmo 'OptimizedPancakeSort' (merge via flips), com animação.
    - flip(k) reverte o prefixo self.arr[0:k] (k elementos).
    - merge(h1, h2) opera sobre o prefixo de comprimento n = h1+h2.
    """
    import time
    # quick guards
    if not hasattr(self, "arr"):
        return
    arr = self.arr
    n_total = len(arr)
    if n_total <= 1:
        return

    _draw = getattr(self, "draw", None)
    _animate = getattr(self, "animate_swap", None)
    _delay = getattr(self, "delay", 0.0)
    sorting_flag = lambda: getattr(self, "sorting", True)

    def sleep_delay():
        if _delay:
            try:
                time.sleep(_delay)
            except Exception:
                pass

    def highlight(idx_map):
        if not _draw:
            return
        try:
            _draw(idx_map)
        except Exception:
            pass

    def do_swap_indices(i, j):
        """Swap arr[i] and arr[j] with animation if possible; update stats."""
        if i == j:
            return
        vi, vj = arr[i], arr[j]
        did_anim = False
        if callable(_animate):
            try:
                _animate(i, j)
                sleep_delay()
                # if animate actually swapped the values, detect by comparing
                if arr[i] == vj and arr[j] == vi:
                    did_anim = True
            except Exception:
                did_anim = False
        if not did_anim:
            # visual pre-highlight
            highlight({i: (255, 0, 0), j: (255, 0, 0)})
            sleep_delay()
            # manual swap
            arr[i], arr[j] = arr[j], arr[i]
            # visual post-highlight
            highlight({i: (0, 255, 0), j: (0, 255, 0)})
            sleep_delay()
        try:
            self.swaps += 1
            self.writes += 2
        except Exception:
            pass

    def flip_prefix(k):
        """Reverse prefix arr[0:k] (k elements)."""
        if k <= 1:
            return
        left = 0
        right = k - 1
        while left < right:
            if not sorting_flag():
                return
            do_swap_indices(left, right)
            left += 1
            right -= 1

    # Merge routine translated do/faithful to original pseudo-code.
    # Operates always on the prefix arr[0:n], where n = h1 + h2.
    def merge_pref(h1, h2):
        """
        Merge two adjacent blocks encoded in the particular pancake-flipped arrangement.
        Works on prefix arr[0:n] where n = h1 + h2.
        Returns True/False according to original logic (we always return True when finished).
        """
        # guard
        if not sorting_flag():
            return False

        n = h1 + h2
        # trivial small case
        if h1 == 1 and h2 == 1:
            # compare arr[0] and arr[1], flip if out of order
            try:
                self.comparisons += 1
            except Exception:
                pass
            if arr[0] > arr[1]:
                flip_prefix(2)
            return True

        m = n // 2

        # branch depending on sizes
        if h2 < h1:
            if h2 < 1:
                return True
            i = 0
            j = h2
            # binary-search-like loop from original
            while i < j:
                if not sorting_flag():
                    return False
                k = (i + j) // 2
                # compare arr[n-1-k-m] > arr[n-1-k]
                idx_a = n - 1 - k - m
                idx_b = n - 1 - k
                # bounds safe-guard (should be in-range by algorithm invariants)
                if idx_a < 0 or idx_b < 0 or idx_a >= n or idx_b >= n:
                    # defensive: break
                    j = k
                    continue
                try:
                    self.comparisons += 1
                except Exception:
                    pass
                if arr[idx_a] > arr[idx_b]:
                    i = k + 1
                else:
                    j = k
            # sequence of flips as in pseudo-code
            flip_prefix(n - m - i)
            flip_prefix(n - i)
            # recursive merges per original
            if merge_pref(h2 - i, i + m - h2):
                flip_prefix(m)
            flip_prefix(n)
            if not merge_pref(i, n - m - i):
                flip_prefix(n - m)
        else:
            # h1 <= h2 branch
            if h1 < 1:
                return False
            i = 0
            j = h1
            while i < j:
                if not sorting_flag():
                    return False
                k = (i + j) // 2
                idx_left = k
                idx_right = k + m
                if idx_left < 0 or idx_right < 0 or idx_left >= n or idx_right >= n:
                    j = k
                    continue
                try:
                    self.comparisons += 1
                except Exception:
                    pass
                if arr[idx_left] < arr[idx_right]:
                    i = k + 1
                else:
                    j = k
            flip_prefix(i)
            flip_prefix(i + m)
            if merge_pref(i + m - h1, h1 - i):
                flip_prefix(m)
            flip_prefix(n)
            if not merge_pref(n - m - i, i):
                flip_prefix(n - m)
        return True

    # recursive sort over prefix length n
    def sort_pref(n):
        """Sort prefix arr[0:n] using recursive scheme from original class."""
        if not sorting_flag():
            return
        if n < 2:
            return
        h = n // 2
        # sort first half
        sort_pref(h)
        if not sorting_flag():
            return
        # flip full prefix
        flip_prefix(n)
        if not sorting_flag():
            return
        # sort the second half (which now sits at front after flip)
        sort_pref(n - h)
        if not sorting_flag():
            return
        # merge the two halves (on prefix length n)
        merge_pref(n - h, h)

    # run on full array prefix
    sort_pref(n_total)



@register("Odd-Even Sort", "O(n²)")
def odd_even(self):
    n = len(self.arr)
    sorted_ = False
    while not sorted_:
        if not self.sorting:
            return
        sorted_ = True
        # fase ímpar
        for i in range(1, n - 1, 2):
            if not self.sorting:
                return
            self.comparisons += 1
            self.draw({i: (255, 0, 0), i + 1: (0, 255, 0)})
            time.sleep(self.delay)
            if self.arr[i] > self.arr[i + 1]:
                self.animate_swap(i, i + 1)
                self.swaps += 1
                self.writes += 2
                sorted_ = False
        # fase par
        for i in range(0, n - 1, 2):
            if not self.sorting:
                return
            self.comparisons += 1
            self.draw({i: (255, 0, 0), i + 1: (0, 255, 0)})
            time.sleep(self.delay)
            if self.arr[i] > self.arr[i + 1]:
                self.animate_swap(i, i + 1)
                self.swaps += 1
                self.writes += 2
                sorted_ = False


@register("Optimized Odd-Even Sort", "O(n²)")
def odd_even_optimized(self):
    """
    Odd-even (transposition) sort otimizado **sem usar left/right**:
    - Mantém dois conjuntos de pares ativos por paridade: `odd_active` (pares (1,2),(3,4),...) e
      `even_active` (pares (0,1),(2,3),...).
    - Em cada iteração:
        1) processa os pares de `odd_active` (fase ímpar) e, para cada swap, ativa os pares vizinhos
           de paridade par para a fase seguinte (i-1,i) e (i+1,i+2);
        2) processa a união `even_active ∪ next_even` (fase par) e, para cada swap, ativa os pares
           vizinhos de paridade ímpar para a próxima iteração.
    - Termina quando **ambos** os conjuntos ficam vazios (não há mais pares que possam ser afetados).

    Essa abordagem evita pular verificações necessárias e, ao mesmo tempo, evita re-checar regiões
    que não foram afetadas por swaps recentes.
    """
    import time

    if not hasattr(self, "arr"):
        return
    arr = self.arr
    n = len(arr)
    if n <= 1:
        return

    _draw = getattr(self, "draw", None)
    _animate = getattr(self, "animate_swap", None)
    _delay = getattr(self, "delay", 0)

    def do_compare(i, j):
        """Desenha/contabiliza uma comparação (i vs j)."""
        try:
            self.comparisons += 1
        except Exception:
            pass
        if _draw:
            try:
                _draw({i: (255, 0, 0), j: (0, 255, 0)})
            except Exception:
                pass
        try:
            time.sleep(_delay)
        except Exception:
            pass

    def do_swap(i, j):
        """Faz o swap, tentando usar animate_swap, com fallback seguro."""
        if i == j:
            return False
        ai, aj = arr[i], arr[j]
        swapped = False
        if callable(_animate):
            try:
                _animate(i, j)
                # checar se de fato trocou
                if arr[i] == aj and arr[j] == ai:
                    swapped = True
            except Exception:
                swapped = False
        if not swapped:
            arr[i], arr[j] = arr[j], arr[i]
            swapped = True
            if _draw:
                try:
                    _draw({i: (0, 0, 255), j: (0, 0, 255)})
                except Exception:
                    pass
            try:
                time.sleep(max(0.01, _delay / 2))
            except Exception:
                pass
        if swapped:
            try:
                self.swaps += 1
                self.writes += 2
            except Exception:
                pass
        return swapped

    # Conjuntos de pares ativos por paridade
    odd_active = set(range(1, n - 1, 2))  # pares (1,2), (3,4), ...
    even_active = set(range(0, n - 1, 2))  # pares (0,1), (2,3), ...

    while (odd_active or even_active) and getattr(self, "sorting", True):
        swapped_any = False

        # =====================
        # Fase ÍMPAR (pares 1,3,5,...)
        # =====================
        next_even = set()
        if odd_active:
            # processa em ordem crescente para estabilidade visual
            for i in sorted(odd_active):
                if not getattr(self, "sorting", True):
                    return
                j = i + 1
                do_compare(i, j)
                if arr[i] > arr[j]:
                    do_swap(i, j)
                    swapped_any = True
                    # ativar vizinhos de paridade PAR para a fase par
                    for nb in (i - 1, i + 1):
                        if 0 <= nb < n - 1 and nb % 2 == 0:
                            next_even.add(nb)
        # Após processar, os pares ímpares atuais foram consumidos
        odd_active.clear()

        # =====================
        # Fase PAR (pares 0,2,4,...)
        # =====================
        # Unimos pares já pendentes com os ativados pela fase ímpar
        work_even = even_active | next_even
        next_odd = set()
        if work_even:
            for i in sorted(work_even):
                if not getattr(self, "sorting", True):
                    return
                j = i + 1
                do_compare(i, j)
                if arr[i] > arr[j]:
                    do_swap(i, j)
                    swapped_any = True
                    # ativar vizinhos de paridade ÍMPAR para a próxima iteração
                    for nb in (i - 1, i + 1):
                        if 0 <= nb < n - 1 and nb % 2 == 1:
                            next_odd.add(nb)
        # Consumimos os pares pares pendentes
        even_active.clear()

        # Preparar próxima iteração: o que a fase par afetou vira ativo ímpar
        odd_active |= next_odd
        # even_active será alimentado na próxima iteração pelos swaps da fase ímpar

        # Se não houve nenhuma troca nas duas fases e não existem pares a processar, termina
        if not swapped_any and not odd_active and not even_active:
            break


@register("Tim Sort", "O(n log n)")
def tim(self):
    RUN = len(self.arr) // 64 if len(self.arr) >= 64 else 1

    def insertion(arr, left, right):
        for i in range(left + 1, right + 1):
            if not self.sorting:
                return
            key = arr[i]
            j = i - 1
            while j >= left:
                if not self.sorting:
                    return
                self.comparisons += 1
                if arr[j] > key:
                    arr[j + 1] = arr[j]
                    self.writes += 1
                    self.draw({j: (255, 0, 0), j + 1: (0, 255, 0)})
                    time.sleep(self.delay)
                    j -= 1
                else:
                    break
            arr[j + 1] = key
            self.writes += 1
            self.draw({j + 1: (0, 255, 0)})
            time.sleep(self.delay)

    def merge(arr, left, mid, right):
        left_part = arr[left : mid + 1]
        right_part = arr[mid + 1 : right + 1]
        self.auxWrites += len(left_part) + len(right_part)
        i = j = 0
        k = left
        while i < len(left_part) and j < len(right_part):
            if not self.sorting:
                return
            self.comparisons += 1
            if left_part[i] <= right_part[j]:
                v = left_part[i]
                i += 1
            else:
                v = right_part[j]
                j += 1
            arr[k] = v
            self.writes += 1
            self.draw({k: (0, 255, 0)})
            time.sleep(self.delay)
            k += 1
        for part in (left_part[i:], right_part[j:]):
            for v in part:
                if not self.sorting:
                    return
                arr[k] = v
                self.writes += 1
                self.draw({k: (0, 255, 0)})
                time.sleep(self.delay)
                k += 1

    n = len(self.arr)
    # insertion em blocos RUN
    for start in range(0, n, RUN):
        end = min(start + RUN - 1, n - 1)
        insertion(self.arr, start, end)
    size = RUN
    while size < n and self.sorting:
        for left in range(0, n, 2 * size):
            mid = min(n - 1, left + size - 1)
            right = min(n - 1, left + 2 * size - 1)
            if mid < right:
                merge(self.arr, left, mid, right)
        size *= 2


@register("Intro Sort", "O(n log n)")
def intro(self):
    n = len(self.arr)
    if n <= 1:
        return
    maxdepth = int(math.floor(math.log2(n)))

    def insertion_sort_range(left, right):
        for i in range(left + 1, right + 1):
            if not self.sorting:
                return
            key = self.arr[i]
            j = i - 1
            while j >= left:
                if not self.sorting:
                    return
                self.comparisons += 1
                if self.arr[j] > key:
                    self.arr[j + 1] = self.arr[j]
                    self.writes += 1
                    self.draw({j: (255, 0, 0), j + 1: (0, 255, 0)})
                    time.sleep(self.delay)
                    j -= 1
                else:
                    break
            self.arr[j + 1] = key
            self.writes += 1
            self.draw({j + 1: (0, 255, 0)})
            time.sleep(self.delay)

    def heapify(n_, i):
        largest = i
        l = 2 * i + 1
        r = 2 * i + 2
        if l < n_:
            self.comparisons += 1
            if self.arr[l] > self.arr[largest]:
                largest = l
        if r < n_:
            self.comparisons += 1
            if self.arr[r] > self.arr[largest]:
                largest = r
        if largest != i:
            self.animate_swap(i, largest)
            self.swaps += 1
            self.writes += 2
            heapify(n_, largest)

    def heapsort_range(left, right):
        size = right - left + 1
        # build heap in place on slice
        for i in range(left + size // 2 - 1, left - 1, -1):
            if not self.sorting:
                return
            heapify_slice(left, size, i)
        for j in range(right, left, -1):
            if not self.sorting:
                return
            self.animate_swap(left, j)
            self.swaps += 1
            self.writes += 2
            heapify_slice(left, j - left, left)

    def heapify_slice(offset, n_, i):
        largest = i
        l = offset + 2 * (i - offset) + 1
        r = offset + 2 * (i - offset) + 2
        if l < offset + n_:
            self.comparisons += 1
            if self.arr[l] > self.arr[largest]:
                largest = l
        if r < offset + n_:
            self.comparisons += 1
            if self.arr[r] > self.arr[largest]:
                largest = r
        if largest != i:
            self.animate_swap(i, largest)
            self.swaps += 1
            self.writes += 2
            heapify_slice(offset, n_, largest)

    def partition(left, right):
        mid = (left + right) // 2
        pivot = self.arr[mid]
        i, j = left, right
        while i <= j:
            while True:
                if not self.sorting:
                    return i, j
                if self.arr[i] < pivot:
                    self.comparisons += 1
                    i += 1
                else:
                    break
            while True:
                if not self.sorting:
                    return i, j
                if self.arr[j] > pivot:
                    self.comparisons += 1
                    j -= 1
                else:
                    break
            if i <= j:
                self.animate_swap(i, j)
                self.swaps += 1
                self.writes += 2
                i += 1
                j -= 1
        return i, j

    def introsort_rec(left, right, depth):
        if not self.sorting:
            return
        if right - left + 1 <= 16:
            insertion_sort_range(left, right)
        elif depth == 0:
            heapsort_range(left, right)
        else:
            i, j = partition(left, right)
            introsort_rec(left, j, depth - 1)
            introsort_rec(i, right, depth - 1)

    introsort_rec(0, n - 1, maxdepth)


@register("Block Sort", "O(n log n)")
def block(self):
    def merge_part(left, mid, right):
        # mescla arr[left..mid] e arr[mid+1..right]
        left_part = self.arr[left : mid + 1]
        right_part = self.arr[mid + 1 : right + 1]
        self.auxWrites += len(left_part) + len(right_part)
        i = j = 0
        k = left
        while i < len(left_part) and j < len(right_part):
            if not self.sorting:
                return
            self.comparisons += 1
            if left_part[i] <= right_part[j]:
                v = left_part[i]
                i += 1
            else:
                v = right_part[j]
                j += 1
            self.arr[k] = v
            self.writes += 1
            self.draw({k: (0, 255, 0)})
            time.sleep(self.delay)
            k += 1
        for tail in (left_part[i:], right_part[j:]):
            for v in tail:
                if not self.sorting:
                    return
                self.arr[k] = v
                self.writes += 1
                self.draw({k: (0, 255, 0)})
                time.sleep(self.delay)
                k += 1

    # simplificação: divisão em blocos, insertion em cada bloco, merge final
    n = len(self.arr)
    block = max(1, int(n**0.5))
    for start in range(0, n, block):
        end = min(n, start + block)
        for i in range(start + 1, end):
            if not self.sorting:
                return
            key = self.arr[i]
            j = i - 1
            while j >= start:
                if not self.sorting:
                    return
                self.comparisons += 1
                if self.arr[j] > key:
                    self.arr[j + 1] = self.arr[j]
                    self.writes += 1
                    self.draw({j: (255, 0, 0), j + 1: (0, 255, 0)})
                    time.sleep(self.delay)
                    j -= 1
                else:
                    break
            self.arr[j + 1] = key
            self.writes += 1
            self.draw({j + 1: (0, 255, 0)})
            time.sleep(self.delay)
    # merge simples
    size = block
    while size < n and self.sorting:
        for left in range(0, n, 2 * size):
            mid = min(n - 1, left + size - 1)
            right = min(n - 1, left + 2 * size - 1)
            if mid < right:
                merge_part(left, mid, right)
        size *= 2
    
    
@register("Gravity Sort", "O(n + m)")
def gravity_sort(self):
    import time

    if not getattr(self, "arr", None):
        return

    # prepare helpers
    draw = getattr(self, "draw", None)
    animate = getattr(self, "animate_swap", None)
    delay = getattr(self, "delay", 0.0)

    def inc(attr, v=1):
        try:
            setattr(self, attr, getattr(self, attr) + v)
        except Exception:
            pass

    # --- prepare values ---
    vals = [int(x) if (isinstance(x, (int, float)) and x >= 0) else 0 for x in self.arr]
    n = len(vals)
    inc('auxWrites', n)

    if n == 0:
        return

    maxv = max(vals)
    if maxv == 0:
        # trivial all zeros
        self.arr[:] = [0] * n
        try:
            self.writes += n
        except Exception:
            pass
        if draw:
            try:
                draw({i: (0, 255, 0) for i in range(n)})
            except Exception:
                pass
        return

    # Fast path: no animation requested -> counting-sort direct
    no_animate = (delay == 0) and (draw is None) and (animate is None)
    if no_animate:
        counts = [0] * (maxv + 1)
        inc('auxWrites', maxv + 1)
        for v in vals:
            counts[v] += 1
        out = []
        for value, c in enumerate(counts):
            if c:
                out.extend([value] * c)
        self.arr[:] = out
        try:
            self.writes += n
        except Exception:
            pass
        return

    # --- Animated path: build beads matrix then drop beads column-by-column ---
    # beads as list of rows: beads[i] is row for element i, length = maxv, 1 = bead present (on top)
    # initial: for each element v, beads[row] = [1]*v + [0]*(maxv - v)
    beads = []
    for v in vals:
        row = [1] * v + [0] * (maxv - v)
        beads.append(row)
    inc('auxWrites', n * maxv)  # conceptual write cost for matrix

    # helper to draw current beads state as an array that visualizer understands:
    # reconstruct current array as counts of beads per row (then reverse for ascending)
    def reconstruct_from_beads():
        # after gravity applied on columns, the final number for the i-th element
        # equals number of beads in beads[i], but the algorithm places the heaviest
        # beads at the bottom rows. We map rows -> element values as final:
        # result_desc[i] = sum(beads[i])  -> descending; for display we keep descending
        result_desc = [sum(row) for row in beads]
        # display as descending (largest first). The visualizer usually shows arr as bars,
        # so we map result_desc directly to arr[0..n-1] (largest at arr[0]).
        return result_desc

    # Show initial state (before any gravity)
    if draw:
        try:
            # show initial columns heights as partial reconstruction
            init_vis = reconstruct_from_beads()
            draw({i: (255, 165, 0) for i in range(len(init_vis))})
        except Exception:
            pass
        time.sleep(delay)

    # Now simulate gravity column by column: for each column j, count beads in column,
    # then set column cells to 0/1 so that beads fall to bottom (i.e., lowest indices filled last).
    cols = maxv
    for j in range(cols):
        if not getattr(self, 'sorting', True):
            return
        # count beads in column j
        sumcol = 0
        for r in range(n):
            if beads[r][j]:
                sumcol += 1
        # fill column j with beads at bottom: rows n-1, n-2, ... up to count
        # note: beads rows are indexed 0..n-1 (top to bottom original), but gravity fills from bottom
        for r in range(n):
            # determine if this row (r) should have a bead after drop
            # bottom positions: r >= n - sumcol  => bead
            beads[r][j] = 1 if r >= n - sumcol else 0

        # optional: show intermediate reconstruction after processing this column
        # reconstruct as counts per row (descending)
        current_desc = reconstruct_from_beads()
        # map to visualization: mark cells proportionally, but simplest is to set self.arr = current_desc
        # so user sees values changing step by step
        try:
            # write to self.arr for visualization
            self.arr[:] = current_desc[:]
            self.writes += n
        except Exception:
            self.arr = current_desc[:]
        # draw highlight: processed column in blue, others orange
        if draw:
            try:
                highlight = {}
                for idx in range(n):
                    highlight[idx] = (255, 165, 0)  # orange base
                # optionally mark rows affected more strongly (those changed this step)
                draw(highlight)
            except Exception:
                pass
        time.sleep(delay / 1.5 if delay else 0)

    # After all columns processed, reconstruct final descending result
    result_desc = [sum(row) for row in beads]  # descending order (largest first)

    # Animate writing final ascending result back to self.arr (small -> large)
    for i, v in enumerate(result_desc):
        if not getattr(self, 'sorting', True):
            return
        if self.arr[i] != v:
            # animate highlight single cell
            if animate:
                try:
                    animate(i, i)
                except Exception:
                    pass
            try:
                self.arr[i] = v
                self.writes += 1
            except Exception:
                self.arr[i] = v
            if draw:
                try:
                    draw({i: (0, 0, 255)})  # blue for write
                except Exception:
                    pass
            time.sleep(delay / 2 if delay else 0)




@register("Patience Sort", "O(n log n)")
def patience(self):
    # 1) Construção das pilhas com visualização
    piles = []
    tops = []
    self.auxWrites += 0  # estrutura inicial (semelhante a alocação dinâmica)
    for idx, v in enumerate(self.arr):
        if not self.sorting:
            return
        i = bisect.bisect_left(tops, v)
        # contagem de comparações (aprox.)
        self.comparisons += len(tops)
        # inserção
        if i < len(piles):
            piles[i].append(v)
            tops[i] = v
            self.auxWrites += 2
        else:
            piles.append([v])
            tops.append(v)
            self.auxWrites += 2
        self.draw({idx: (255, 0, 0)})
        time.sleep(self.delay)

    # 2) Ordena cada pilha com Selection Sort (sem visualização extra)
    for pile in piles:
        if not self.sorting:
            return
        m = len(pile)
        self.auxWrites += m  # conta memória local usada
        for j in range(m):
            min_idx = j
            for k in range(j + 1, m):
                if pile[k] < pile[min_idx]:
                    min_idx = k
            if min_idx != j:
                pile[j], pile[min_idx] = pile[min_idx], pile[j]
                self.auxWrites += 2

    # 3) K-way merge com heap e visualização padrão
    if piles:
        heap = [(pile[0], idx, 0) for idx, pile in enumerate(piles)]
        self.auxWrites += len(heap)
    else:
        heap = []
    heapq.heapify(heap)

    i = 0
    while heap and self.sorting:
        val, pile_idx, pos = heapq.heappop(heap)
        self.arr[i] = val
        self.writes += 1
        self.draw({i: (0, 255, 0)})
        time.sleep(self.delay)
        i += 1
        if pos + 1 < len(piles[pile_idx]):
            nxt = piles[pile_idx][pos + 1]
            heapq.heappush(heap, (nxt, pile_idx, pos + 1))
            self.auxWrites += 1


@register("Bitonic Sort (recursive)", "O(log² n)")
def bitonic_sort_recursive(self):
    def compare(i, j, dir):
        if not self.sorting:
            return
        self.comparisons += 1
        if (dir and self.arr[i] > self.arr[j]) or (
            not dir and self.arr[i] < self.arr[j]
        ):
            self.animate_swap(i, j)
            self.swaps += 1
            self.writes += 2
            time.sleep(self.delay)

    def greatest_power_of_two_less_than(n):
        k = 1
        while k < n:
            k <<= 1
        return k >> 1

    def bitonic_merge(lo, cnt, dir):
        if cnt > 1 and self.sorting:
            m = greatest_power_of_two_less_than(cnt)
            for i in range(lo, lo + cnt - m):
                compare(i, i + m, dir)
            bitonic_merge(lo, m, dir)
            bitonic_merge(lo + m, cnt - m, dir)

    def sort_rec(lo, cnt, dir):
        if cnt > 1 and self.sorting:
            half = cnt // 2
            sort_rec(lo, half, not dir)
            sort_rec(lo + half, cnt - half, dir)
            bitonic_merge(lo, cnt, dir)

    sort_rec(0, len(self.arr), True)


@register("Bitonic Sort (iterative)", "O(n log² n)")
def bitonic_iterative(self):
    n = len(self.arr)

    # comparador forward-only: só i<j e j<n
    def comparator(i, j):
        if not self.sorting:
            return
        if i < j < n:
            self.comparisons += 1
            if self.arr[i] > self.arr[j]:
                self.animate_swap(i, j)
                self.swaps += 1
                self.writes += 2

    k = 2
    # k cresce até cobrir a maior potência de 2 acima de n
    while (k >> 1) < n and self.sorting:
        swapped = False
        # primeiro conjunto de comparadores de tamanho k
        for i in range(n):
            if not self.sorting:
                return
            j = i ^ (k - 1)
            self.draw({i: (255, 0, 0), j: (0, 255, 0)})
            time.sleep(self.delay)
            comparator(i, j)
            swapped = True
        # depois os subpassos de merge para j = k/2, k/4, …, 1
        j = k >> 1
        while j > 0 and self.sorting:
            for i in range(n):
                if not self.sorting:
                    return
                l = i ^ j
                self.draw({i: (255, 0, 0), l: (0, 255, 0)})
                time.sleep(self.delay)
                comparator(i, l)
                swapped = True
            j >>= 1
        if not swapped:
            break
        k <<= 1


@register("Stooge Sort", "≈O(n^(log₃2))")
def stooge(self):
    def _stooge(l, h):
        if l >= h or not self.sorting:
            return
        self.comparisons += 1
        if self.arr[l] > self.arr[h]:
            self.animate_swap(l, h)
            self.swaps += 1
            self.writes += 2
        if h - l + 1 > 2:
            t = (h - l + 1) // 3
            _stooge(l, h - t)
            _stooge(l + t, h)
            _stooge(l, h - t)

    _stooge(0, len(self.arr) - 1)


@register("Less Bogo Sort", "O(n³)")
def less_bogo(self):
    n = len(self.arr)
    if n <= 1:
        return

    for i in range(n - 1):
        if not self.sorting:
            return

        # repetir shuffles até que o menor da cauda esteja em i
        while self.sorting:
            tail = self.arr[i:]
            # determina menor valor na cauda
            min_val = tail[0]
            for e in tail:
                if not self.sorting:
                    return
                time.sleep(self.delay / 5)
                self.draw({self.arr.index(e): (255, 0, 0)})
                self.comparisons += 1
                if e < min_val:
                    min_val = e
            # localiza todas as posições do menor (relativas ao array inteiro)
            min_positions = [
                idx for idx, v in enumerate(self.arr) if idx >= i and v == min_val
            ]

            # estado visual antes do embaralhamento
            draw_map = {i: (240, 240, 40)}  # alvo
            for p in min_positions:
                draw_map[p] = (0, 0, 255)  # menores
            self.draw(draw_map)
            time.sleep(self.delay)

            # se já estiver no lugar, fixe e siga
            if self.arr[i] == min_val:
                time.sleep(self.delay / 2)
                break

            # embaralha a cauda
            random.shuffle(tail)
            self.arr[i:] = tail
            self.writes += len(tail)

            time.sleep(self.delay)


@register("QuickHeapSort (QuickLL)", "O(n log n)")
def quick_heap_sort_ll(self):
    """Hybrid Quick+Heap Sort (correct and animated).

    Estratégia:
      1) Particiona (Lomuto) com desenhos em cada comparação.
      2) Em cada passo, escolhe o lado menor do pivô e ordena **com HeapSort in-place** esse lado.
         O lado restante continua o laço (tail-recursion), garantindo que ambos os lados serão ordenados.
      3) Segmentos pequenos usam Insertion Sort para reduzir overhead.

    Usa `self.draw`, `self.animate_swap` e `self.delay` para animar comparações e trocas.
    Atualiza `self.comparisons`, `self.swaps`, `self.writes` quando presentes.
    """
    import time

    if not hasattr(self, "arr"):
        return
    arr = self.arr
    n = len(arr)
    if n <= 1:
        return

    _delay = getattr(self, "delay", 0.0)
    _draw = getattr(self, "draw", None)
    _animate = getattr(self, "animate_swap", None)

    def inc(attr, v=1):
        try:
            setattr(self, attr, getattr(self, attr) + v)
        except Exception:
            pass

    def draw_mark(mapping):
        if _draw:
            try:
                _draw(mapping)
            except Exception:
                pass

    def draw_compare(i, j):
        # vermelho x verde para comparação
        draw_mark({i: (255, 0, 0), j: (0, 255, 0)})
        time.sleep(_delay)

    def do_swap(i, j):
        # troca segura + animação
        if i == j:
            draw_mark({i: (255, 165, 0)})  # marcar posição tocada
            time.sleep(_delay)
            return
        vi, vj = arr[i], arr[j]
        swapped = False
        if callable(_animate):
            try:
                _animate(i, j)
                time.sleep(_delay)
                # verificar se de fato trocou
                if arr[i] == vj and arr[j] == vi:
                    swapped = True
            except Exception:
                swapped = False
        if not swapped:
            arr[i], arr[j] = arr[j], arr[i]
            time.sleep(_delay)
        inc("swaps", 1)
        inc("writes", 2)
        draw_mark({i: (0, 0, 255), j: (0, 0, 255)})
        time.sleep(_delay)

    # ---------- Partição (Lomuto) ----------
    def partition(lo, hi):
        piv_idx = hi - 1
        pivot = arr[piv_idx]
        i = lo
        for j in range(lo, hi - 1):
            draw_compare(j, piv_idx)
            inc("comparisons", 1)
            if arr[j] <= pivot:
                do_swap(i, j)
                i += 1
        do_swap(i, piv_idx)
        return i

    # ---------- Insertion Sort (para slices pequenos) ----------
    def insertion_sort(lo, hi):
        for i in range(lo + 1, hi):
            key = arr[i]
            j = i - 1
            while j >= lo:
                draw_compare(j, i)
                inc("comparisons", 1)
                if arr[j] <= key:
                    break
                arr[j + 1] = arr[j]
                inc("writes", 1)
                draw_mark({j: (255, 165, 0), j + 1: (255, 165, 0)})
                time.sleep(_delay)
                j -= 1
            if arr[j + 1] != key:
                arr[j + 1] = key
                inc("writes", 1)
                draw_mark({j + 1: (0, 0, 255)})
                time.sleep(_delay)

    # ---------- HeapSort in-place em arr[lo:hi) ----------
    def sift_down(lo, heap_size, t):
        # t é índice relativo (0..heap_size-1)
        while True:
            li = 2 * t + 1
            ri = li + 1
            largest = t
            if li < heap_size:
                draw_compare(lo + li, lo + largest)
                inc("comparisons", 1)
                if arr[lo + li] > arr[lo + largest]:
                    largest = li
            if ri < heap_size:
                draw_compare(lo + ri, lo + largest)
                inc("comparisons", 1)
                if arr[lo + ri] > arr[lo + largest]:
                    largest = ri
            if largest == t:
                break
            do_swap(lo + t, lo + largest)
            t = largest

    def heapsort_segment(lo, hi):
        m = hi - lo
        if m <= 1:
            return
        # construir heap (max-heap)
        for t in range(m // 2 - 1, -1, -1):
            if not getattr(self, "sorting", True):
                return
            sift_down(lo, m, t)
        # extrair
        for end in range(m - 1, 0, -1):
            if not getattr(self, "sorting", True):
                return
            do_swap(lo, lo + end)
            sift_down(lo, end, 0)

    # ---------- Laço principal Quick+Heap ----------
    lo, hi = 0, n
    while hi - lo > 1 and getattr(self, "sorting", True):
        k = partition(lo, hi)
        left = k - lo
        right = hi - (k + 1)
        # Ordena totalmente o lado menor por HeapSort, segue no lado maior
        if left <= right:
            heapsort_segment(lo, k)
            lo = k + 1
        else:
            heapsort_segment(k + 1, hi)
            hi = k
            
            

@register("QuickHeapSort (QuickLR)", "O(n log n)")
def quick_heap_sort_lr(self):
    """Hybrid Quick+Heap Sort (correct and animated).

    Estratégia:
      1) Particiona (Lomuto) com desenhos em cada comparação.
      2) Em cada passo, escolhe o lado menor do pivô e ordena **com HeapSort in-place** esse lado.
         O lado restante continua o laço (tail-recursion), garantindo que ambos os lados serão ordenados.
      3) Segmentos pequenos usam Insertion Sort para reduzir overhead.

    Usa `self.draw`, `self.animate_swap` e `self.delay` para animar comparações e trocas.
    Atualiza `self.comparisons`, `self.swaps`, `self.writes` quando presentes.
    """
    import time

    if not hasattr(self, "arr"):
        return
    arr = self.arr
    n = len(arr)
    if n <= 1:
        return

    _delay = getattr(self, "delay", 0.0)
    _draw = getattr(self, "draw", None)
    _animate = getattr(self, "animate_swap", None)

    def inc(attr, v=1):
        try:
            setattr(self, attr, getattr(self, attr) + v)
        except Exception:
            pass

    def draw_mark(mapping):
        if _draw:
            try:
                _draw(mapping)
            except Exception:
                pass

    def draw_compare(i, j):
        # vermelho x verde para comparação
        draw_mark({i: (255, 0, 0), j: (0, 255, 0)})
        time.sleep(_delay)

    def do_swap(i, j):
        # troca segura + animação
        if i == j:
            draw_mark({i: (255, 165, 0)})  # marcar posição tocada
            time.sleep(_delay)
            return
        vi, vj = arr[i], arr[j]
        swapped = False
        if callable(_animate):
            try:
                _animate(i, j)
                time.sleep(_delay)
                # verificar se de fato trocou
                if arr[i] == vj and arr[j] == vi:
                    swapped = True
            except Exception:
                swapped = False
        if not swapped:
            arr[i], arr[j] = arr[j], arr[i]
            time.sleep(_delay)
        inc("swaps", 1)
        inc("writes", 2)
        draw_mark({i: (0, 0, 255), j: (0, 0, 255)})
        time.sleep(_delay)

    # ---------- Partição (LR: left-right scan, retorna posição final do pivô) ----------
    def partition(lo, hi):
        # pivot = arr[hi-1] (mantemos o pivô no fim para compatibilidade)
        piv_idx = hi - 1
        pivot = arr[piv_idx]
        i = lo
        j = hi - 2

        while True:
            # avança i até encontrar elemento > pivot
            while i <= j:
                draw_compare(i, piv_idx)
                inc("comparisons", 1)
                if arr[i] <= pivot:
                    i += 1
                else:
                    break

            # recua j até encontrar elemento <= pivot
            while j >= i:
                draw_compare(j, piv_idx)
                inc("comparisons", 1)
                if arr[j] > pivot:
                    j -= 1
                else:
                    break

            if i >= j:
                break

            # swap cruzado
            do_swap(i, j)
            i += 1
            j -= 1

        # coloca pivô em i (posição correta)
        do_swap(i, piv_idx)
        return i


    # ---------- HeapSort in-place em arr[lo:hi) ----------
    def sift_down(lo, heap_size, t):
        # t é índice relativo (0..heap_size-1)
        while True:
            li = 2 * t + 1
            ri = li + 1
            largest = t
            if li < heap_size:
                draw_compare(lo + li, lo + largest)
                inc("comparisons", 1)
                if arr[lo + li] > arr[lo + largest]:
                    largest = li
            if ri < heap_size:
                draw_compare(lo + ri, lo + largest)
                inc("comparisons", 1)
                if arr[lo + ri] > arr[lo + largest]:
                    largest = ri
            if largest == t:
                break
            do_swap(lo + t, lo + largest)
            t = largest

    def heapsort_segment(lo, hi):
        m = hi - lo
        if m <= 1:
            return
        # construir heap (max-heap)
        for t in range(m // 2 - 1, -1, -1):
            if not getattr(self, "sorting", True):
                return
            sift_down(lo, m, t)
        # extrair
        for end in range(m - 1, 0, -1):
            if not getattr(self, "sorting", True):
                return
            do_swap(lo, lo + end)
            sift_down(lo, end, 0)

    # ---------- Laço principal Quick+Heap ----------
    lo, hi = 0, n
    while hi - lo > 1 and getattr(self, "sorting", True):
        k = partition(lo, hi)
        left = k - lo
        right = hi - (k + 1)
        # Ordena totalmente o lado menor por HeapSort, segue no lado maior
        if left <= right:
            heapsort_segment(lo, k)
            lo = k + 1
        else:
            heapsort_segment(k + 1, hi)
            hi = k


@register("Stalin Sort", "O(n)")
def stalin(self):
    if not hasattr(self, "arr"):
        return
    arr = self.arr
    n = len(arr)
    if n <= 1:
        return

    last = arr[0]
    write_idx = 1
    for i in range(1, n):
        if not self.sorting:
            return
        self.comparisons += 1
        self.draw({i: (255, 0, 0), write_idx - 1: (0, 255, 0)})
        time.sleep(self.delay)
        if arr[i] >= last:
            if i != write_idx:
                arr[write_idx] = arr[i]
                self.writes += 1
                self.draw({write_idx: (0, 0, 255)})
                time.sleep(self.delay)
            last = arr[i]
            write_idx += 1
    # preencher o resto com None (ou outro valor neutro)
    for i in range(write_idx, n):
        if not self.sorting:
            return
        arr[i] = 0
        self.writes += 1
        self.draw({i: (128, 128, 128)})
        time.sleep(self.delay)
        

@register("Merciful Stalin Sort", "O(n log n)")
def merciful_stalin_sort(self):
    import time

    if not hasattr(self, "arr"):
        return

    n = len(self.arr)
    if n <= 1:
        return

    draw = getattr(self, "draw", None)
    delay = getattr(self, "delay", 0)
    animate = getattr(self, "animate_swap", None)
    sorting_flag = lambda: getattr(self, "sorting", True)

    # Mescla duas listas ordenadas (listas Python) — retorna lista nova
    def merge_lists(a, b):
        i = j = 0
        out = []
        while i < len(a) and j < len(b):
            if a[i] <= b[j]:
                out.append(a[i]); i += 1
            else:
                out.append(b[j]); j += 1
        if i < len(a):
            out.extend(a[i:])
        if j < len(b):
            out.extend(b[j:])
        return out

    # Núcleo recursivo trabalhando em listas Python, atualiza self.comparisons
    def _merciful_core(lst):
        if len(lst) <= 1:
            return lst[:]

        # forward pass: mantem subsequencia não-decrescente
        forward_sorted = []
        forward_remaining = []
        prev = None
        for x in lst:
            if not sorting_flag():
                return []
            try:
                self.comparisons += 1
            except Exception:
                pass
            if prev is None or x >= prev:
                forward_sorted.append(x)
                prev = x
            else:
                forward_remaining.append(x)

        # backward pass sobre forward_remaining (direita -> esquerda)
        backward_sorted = []
        backward_remaining = []
        prev = None
        for x in reversed(forward_remaining):
            if not sorting_flag():
                return []
            try:
                self.comparisons += 1
            except Exception:
                pass
            if prev is None or x <= prev:
                backward_sorted.append(x)
                prev = x
            else:
                backward_remaining.append(x)

        backward_sorted.reverse()  # coloca em ordem ascendente
        merged = merge_lists(forward_sorted, backward_sorted)

        if not backward_remaining:
            return merged

        # resta ordenar recursivamente os remanescentes na ordem original
        remaining_orig = list(reversed(backward_remaining))
        sorted_remaining = _merciful_core(remaining_orig)
        if not sorting_flag():
            return []
        return merge_lists(merged, sorted_remaining)

    # executa o núcleo sobre uma cópia da array (trabalhamos com lista para facilidade)
    working_list = list(self.arr)
    sorted_list = _merciful_core(working_list)
    if not sorting_flag():
        return

    # --- Escreve o resultado em self.arr *in-place*, com animação ---
    # conjunto de índices já fixos (devem permanecer verdes permanentemente)
    fixed = set()

    def draw_state(write_idx=None, highlight=None):
        if not draw:
            return
        dm = {}
        # mantidos em verde permanente
        for idx in fixed:
            dm[idx] = (0, 255, 0)
        # próximo a escrever em amarelo (se não estiver já marcado)
        if write_idx is not None and write_idx not in dm:
            dm[write_idx] = (255, 165, 0)
        # destaque pontual (azul)
        if highlight is not None:
            dm[highlight] = (0, 0, 255)
        try:
            draw(dm)
        except Exception:
            pass

    # Escreve elemento-a-elemento na self.arr usando atribuição direta,
    # animando cada escrita. Mantém os elementos fixos em verde permanentemente.
    for i, v in enumerate(sorted_list):
        if not sorting_flag():
            return
        # desenho antes da escrita
        draw_state(write_idx=i)
        time.sleep(delay)

        # se o valor já estiver nessa posição, tratamos como fixo sem escrever
        if self.arr[i] != v:
            # tentativa de animação de escrita: se animate_swap existe, chamamos com (i,i)
            # (convenção: alguns front-ends usam animate_swap(i,i) como destaque)
            if callable(animate):
                try:
                    animate(i, i)
                except Exception:
                    pass
            # escrita real
            try:
                self.arr[i] = v
            except Exception:
                # fallback: tenta slice assignment parcial (último recurso)
                try:
                    self.arr[i:i+1] = [v]
                except Exception:
                    # se não der, aborta com o estado atual
                    return
            try:
                self.writes += 1
            except Exception:
                pass

        # marca como fixo e desenha estado com fixos em verde e o índice escrito em azul
        fixed.add(i)
        draw_state(highlight=i)
        time.sleep(delay)

