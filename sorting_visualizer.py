import pygame
import random
import time
import threading
from sorting_algorithms import SORT_ALGOS

pygame.init()
FONT = pygame.font.SysFont("consolas", 15)
BIGFONT = pygame.font.SysFont("consolas", 18, bold=True)


class SortingVisualizer:
    def __init__(self, width=1250, height=600, info_width=226):
        self.width, self.height, self.info_w = width, height, info_width
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption(
            f"Sorting Algorithm Visualizer ({len(list(SORT_ALGOS))} algoritms)",
        )
        self.clock = pygame.time.Clock()
        self.running = True
        # slider limits
        self.min_size, self.max_size = 10, self.width - self.info_w
        self.min_delay_ms, self.max_delay_ms = 0, 100
        # initial controls
        self.size = 256
        self.delay_ms = 1
        self.delay = self.delay_ms / 1000.0
        self.shuffle_types = [
            "Random",
            "Sorted",
            "Reversed",
            "Many_Similar",
            "Pipe_Organ",
            "Almost_Sorted",
            "Scrambled_Tail",
            "Scrambled_Head",
            "N-2_Equal",
            "Odds_Ordered_Evens_Scrambled",
            "Odds_Ordered_Evens_Reverse",
            "Odds_Ascending_Evens_Descending",
            "Final_Merge",
            "Sawtooth",
            "Sorted_Swapped",
            "Final_Merge_Reversed",
            "Binary_Search_Tree",
            "Bitonic_Final",
            "Final_Radix",
        ]
        self.shuffle_i = 0
        self.algo_i = 0
        self.sorting = False
        self.verifying = False
        self.sorted = False
        self.stable = False
        self.stability_test = False
        self.stable_list = []
        # dragging flags
        self.drag_delay = False
        self.drag_size = False
        self.reset_stats()
        self.shuffle()

    def reset_stats(self):
        self.writes = self.swaps = self.comparisons = self.auxWrites = 0

    def shuffle(self):
        import random
        self.sorting = False
        self.verifying = False
        self.reset_stats()
        n = self.size
        t = self.shuffle_types[self.shuffle_i]

        if t == "Random":
            a = list(range(1, n + 1))
            random.shuffle(a)

        elif t == "Sorted":
            a = list(range(1, n + 1))

        elif t == "Reversed":
            a = list(range(1, n + 1))
            a.sort(reverse=True)

        elif t == "Many_Similar":
            g = max(n // 10, 1) + 1
            vals = [i for i in range(1, g)] if n > 10 else [1]
            amount = n // len(vals) + 1
            a = [v for v in vals for _ in range(amount)][:n]
            random.shuffle(a)

        elif t == "Pipe_Organ":
            first_half = list(range(1, n + 1, 2))
            second_half = list(range(2, n + 1, 2))
            a = list(first_half + second_half[::-1])
            

        elif t == "Almost_Sorted":
            a = list(range(1, n + 1))
            for _ in range(n // 5):
                i1, i2 = random.sample(range(n), 2)
                a[i1], a[i2] = a[i2], a[i1]

        elif t == "Scrambled_Tail" or t == "Scrambled_Head":
            a = list(range(1, n + 1))
            h = n // 5
            part = random.sample(a, h)
            for it in part:
                a.remove(it)

            if t == "Scrambled_Tail":
                a.extend(part)
            else:
                a = part + a

        elif t == "N-2_Equal":
            a = [2] * (n - 2) + [1] + [3]
            random.shuffle(a)

        elif t == "Odds_Ordered_Evens_Scrambled" or t == "Odds_Ordered_Evens_Reverse":
            odds = list(range(1, n + 1, 2))
            evens = list(range(2, n + 1, 2))

            if t == "Odds_Ordered_Evens_Scrambled":
                random.shuffle(evens)
            else:
                evens.reverse()
            arr = []
            for o, e in zip(odds, evens):
                arr.append(o)
                arr.append(e)
            if len(odds) > len(evens):
                arr.append(odds[-1])
            a = arr

        elif t == "Odds_Ascending_Evens_Descending":
            odds = list(range(1, n // 2 + 1))
            evens = list(range(n // 2, n + 1))[::-1]
            arr = []
            for o, e in zip(odds, evens):
                arr.append(o)
                arr.append(e)
            if len(odds) > len(evens):
                arr.append(odds[-1])
            a = arr

        elif t == "Final_Merge":
            first_half = list(range(1, n + 1, 2))
            second_half = list(range(2, n + 1, 2))
            a = list(first_half + second_half)

        elif t == "Sawtooth":
            sub = [i for i in range(1, n // 4 + 1)]
            a = sub * 4

        elif t == "Sorted_Swapped":
            f = list(range(1, n // 2 + 1))
            s = list(range(n // 2 + 1, n + 1))
            a = list(s + f)

        elif t == "Final_Merge_Reversed":
            first_half = list(range(1, n + 1, 2))
            second_half = list(range(2, n + 1, 2))
            a = list(first_half + second_half)[::-1]

        elif t == "Binary_Search_Tree":
            from collections import deque

            class _Node:
                __slots__ = ("val", "left", "right")

                def __init__(self, v):
                    self.val = v
                    self.left = None
                    self.right = None

            def build_bst(sorted_arr):
                if not sorted_arr:
                    return None
                mid = len(sorted_arr) // 2
                root = _Node(sorted_arr[mid])
                root.left = build_bst(sorted_arr[:mid])
                root.right = build_bst(sorted_arr[mid + 1 :])
                return root

            def level_order(root):
                if root is None:
                    return []
                q = deque([root])
                out = []
                while q:
                    node = q.popleft()
                    out.append(node.val)
                    if node.left:
                        q.append(node.left)
                    if node.right:
                        q.append(node.right)
                return out

            sorted_input = list(range(1, n + 1))
            bst_root = build_bst(sorted_input)
            a = level_order(bst_root)

        elif t == "Bitonic_Final":
            first_half = list(range(1, n + 1, 2))
            second_half = list(range(2, n + 1, 2))
            a = list(first_half[::-1] + second_half)

        elif t == "Final_Radix":
            # começa ordenado e aplica UMA passada estável de radix (bucket por v % base)
            import math

            base = 2 ** max(1, int(math.log2(n) - 1)) + 1
            a = list(range(1, n + 1))
            buckets = [[] for _ in range(base)]
            for v in a:
                buckets[v % base].append(v)
            a = []
            for b in buckets:
                if b:
                    a.extend(b)
        
        self.arr = list(a)

    def verify_visual(self):
        verify_show = 0.5
        if self.verifying:
            return
        self.verifying = True

        n = len(self.arr)
        if n <= 1:
            # trivialmente ordenado
            self.draw({i: (0, 255, 0) for i in range(n)})
            pygame.display.flip()
            time.sleep(verify_show)
            self.verifying = False
            return

        # referências locais para velocidade
        draw = self.draw
        arr = self.arr
        flip = pygame.display.flip
        sleep = time.sleep

        # pré-cria overlays pesados uma vez
        red_overlay = {i: (255, 0, 0) for i in range(n)}
        green_overlay = {i: (0, 255, 0) for i in range(n)}

        # overlay reutilizável para as comparações corrente
        overlay = {}
        prev_i = None

        throttle = max(1, n // 200)  # desenha ~200 frames no total (aprox)

        # Step 1: check sorted order com animação reduzida
        for i in range(1, n):
            if not getattr(self, "sorting", True):
                self.verifying = False
                return

            # atualiza overlay em-place (remove highlight anterior, adiciona os novos)
            if prev_i is not None:
                overlay.pop(prev_i, None)
                overlay.pop(prev_i - 1, None)

            overlay[i] = (255, 200, 0)
            overlay[i - 1] = (255, 240, 0)
            prev_i = i

            # desenha apenas quando for necessário (throttle)
            if throttle == 1 or (i % throttle) == 0:
                draw(overlay)
                flip()

            # verificação do ordenamento (checar sempre; não afeta desenho)
            if arr[i] < arr[i - 1]:
                # falha: mostra tudo vermelho e sai
                draw(red_overlay)
                flip()
                time.sleep(verify_show)
                self.verifying = False
                return

        # final: sucesso — pinta tudo de verde (garante que usuário veja)
        draw(green_overlay)
        flip()
        sleep(verify_show)

        # permitir que a verificação de estabilidade gerencie sua própria flag
        self.verifying = False
        if self.stability_test:
            self.verify_stability_visual()

    def verify_stability_visual(self):
        # Verifica estabilidade assumindo que, no caso de Stability_Test,
        # self.arr contém objetos com .v (value) e .id (original id).
        import time
        from collections import defaultdict

        verify_show = 0.5
        if getattr(self, "verifying", False):
            return
        self.verifying = True

        n = len(self.arr)
        if n <= 1:
            if getattr(self, "draw", None):
                self.draw({i: (0, 255, 0) for i in range(n)})
            try:
                pygame.display.flip()
            except Exception:
                pass
            time.sleep(verify_show)
            self.verifying = False
            return

        draw = getattr(self, "draw", None)
        arr = self.arr
        flip = getattr(pygame.display, "flip", lambda: None)
        sleep = time.sleep

        # fast overlays
        red_overlay = {i: (255, 0, 0) for i in range(n)}
        green_overlay = {i: (0, 255, 0) for i in range(n)}

        # Step A: verifica ordenação por valor (garante primeiro que está sorted)
        for i in range(1, n):
            if not getattr(self, "sorting", True):
                self.verifying = False
                return
            # comparação visual leve
            if draw:
                try:
                    draw({i: (255, 200, 0), i - 1: (255, 240, 0)})
                except Exception:
                    pass
            try:
                self.comparisons += 1
            except Exception:
                pass
            # extrai valores para comparar (compatível com int ou Elem)
            vi = getattr(arr[i], "v", arr[i])
            vprev = getattr(arr[i - 1], "v", arr[i - 1])
            if vi < vprev:
                # não ordenado
                if draw:
                    try:
                        draw(red_overlay)
                    except Exception:
                        pass
                try:
                    flip()
                except Exception:
                    pass
                print("Not sorted!")
                self.verifying = False
                return

        # Step B: verificar estabilidade — só se self.stable True e se arr elementos tiverem .id
        if not getattr(self, "stable", False) or not getattr(self, "stable_list", None):
            # sem teste de estabilidade solicitado; apenas sinaliza sucesso
            if draw:
                try:
                    draw(green_overlay)
                except Exception:
                    pass
            try:
                flip()
            except Exception:
                pass
            sleep(verify_show)
            print("Sorted (stability not requested).")
            self.verifying = False
            return

        # constrói grupos por valor em ordem atual e checa ids não-decrescentes
        groups = defaultdict(list)
        for e in arr:
            # se for objeto com .v/.id, use; se for tupla (v,id), use também; se for int, não há ids
            if hasattr(e, "v") and hasattr(e, "id"):
                groups[e.v].append(e.id)
            elif isinstance(e, tuple) and len(e) == 2:
                groups[e[0]].append(e[1])
            else:
                # elemento não tem id; não é possível checar estabilidade confiavelmente
                groups[getattr(e, "v", e)].append(None)

        unstable_found = False
        problematic_value = None
        problematic_ids = None

        for v, ids in groups.items():
            # se ids contiver None, não é um teste de estabilidade significativo
            if any(x is None for x in ids):
                continue
            # se a ordem dos ids não for não-decrecente -> instável
            if ids != sorted(ids):
                unstable_found = True
                problematic_value = v
                problematic_ids = ids
                break

        if unstable_found:
            if draw:
                try:
                    draw(red_overlay)
                except Exception:
                    pass
            try:
                flip()
            except Exception:
                pass
            print(
                "Not Stable! problem value:",
                problematic_value,
                "ids order:",
                problematic_ids,
            )
            sleep(verify_show)
            self.verifying = False
            return
        else:
            if draw:
                try:
                    draw(green_overlay)
                except Exception:
                    pass
            try:
                flip()
            except Exception:
                pass
            sleep(verify_show)
            print("Stable!")
            self.verifying = False
            return

    def draw(self, color_positions=None):
        if color_positions is None:
            color_positions = {}
        self.screen.fill((255, 255, 255))
        iw, hh, aw = self.info_w, self.height, self.width - self.info_w
        x, y = 10, 10
        name = list(SORT_ALGOS)[self.algo_i]
        complexity = list(SORT_ALGOS[name])[1]
        for txt in [
            f"Algorithm: {name}, Time Complexity: {complexity}, Shuffle type: {self.shuffle_types[self.shuffle_i]}",
            f"Comps: {self.comparisons}",
            f"Swaps: {self.swaps}",
            f"Writes: {self.writes}",
            f"WritesAux: {self.auxWrites}",
        ]:
            surf = FONT.render(txt, True, (0, 0, 0))
            self.screen.blit(surf, (x, y))
            y += surf.get_height() + 4
        # delay slider
        surf = BIGFONT.render(f"Delay: {self.delay_ms} ms", True, (0, 0, 0))
        self.screen.blit(surf, (x, y))
        y += surf.get_height() + 4
        self.sd_rect = pygame.Rect(x, y, iw - 2 * x, 10)
        pygame.draw.rect(self.screen, (200, 200, 200), self.sd_rect)
        kx = (
            x
            + (
                (self.delay_ms - self.min_delay_ms)
                / (self.max_delay_ms - self.min_delay_ms)
            )
            * self.sd_rect.width
        )
        pygame.draw.rect(
            self.screen, (100, 100, 100), (kx - 5, y - 5, 10, self.sd_rect.height + 10)
        )
        y += self.sd_rect.height + 20
        # size slider
        self.last_slider_y = y
        surf = BIGFONT.render(f"Size: {self.size}", True, (0, 0, 0))
        self.screen.blit(surf, (x, y))
        y += surf.get_height() + 4
        self.sz_rect = pygame.Rect(x, y, iw - 2 * x, 10)
        pygame.draw.rect(self.screen, (200, 200, 200), self.sz_rect)
        k2 = (
            x
            + ((self.size - self.min_size) / (self.max_size - self.min_size))
            * self.sz_rect.width
        )
        pygame.draw.rect(
            self.screen, (100, 100, 100), (k2 - 5, y - 5, 10, self.sz_rect.height + 10)
        )
        # draw array
        area = pygame.Rect(self.info_w, 40, aw, hh - 50)
        pygame.draw.rect(self.screen, (255, 255, 255), area)
        bw = area.width / max(len(self.arr), 1)
        mx = max(self.arr)
        for i, v in enumerate(self.arr):
            h = int(v / mx * area.height)
            x0 = area.left + i * bw
            color = color_positions.get(i, (30, 144, 255))
            pygame.draw.rect(self.screen, color, (x0, area.bottom - h, bw, h))
        pygame.display.flip()

    def animate_swap(self, i, j):
        if not self.sorting:
            return
        self.arr[i], self.arr[j] = self.arr[j], self.arr[i]
        self.swaps += 1
        self.writes += 2
        self.comparisons += 1
        self.draw({i: (255, 0, 0), j: (0, 255, 0)})
        time.sleep(self.delay)

    def run_sort(self):
        self.sorting = True
        name = list(SORT_ALGOS)[self.algo_i]
        fn, _ = SORT_ALGOS[name]
        fn(self)
        self.verify_visual()
        self.sorting = False

    def mainloop(self):
        while self.running:
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    self.running = False
                elif e.type == pygame.KEYDOWN:
                    k = e.key
                    if k == pygame.K_ESCAPE:
                        self.running = False
                    elif k == pygame.K_r and self.sorting:
                        self.sorting = False
                        self.verifying = False
                        self.reset_stats()
                        self.shuffle()
                    elif k == pygame.K_s and not self.sorting:
                        self.reset_stats()
                        self.shuffle()
                    elif k == pygame.K_SPACE and not self.sorting:
                        threading.Thread(target=self.run_sort, daemon=True).start()
                    elif k == pygame.K_a and not self.sorting:
                        self.algo_i = (self.algo_i - 1) % len(SORT_ALGOS)
                        self.reset_stats()
                        self.shuffle()
                    elif k == pygame.K_d and not self.sorting:
                        self.algo_i = (self.algo_i + 1) % len(SORT_ALGOS)
                        self.reset_stats()
                        self.shuffle()
                    elif k in (pygame.K_q, pygame.K_w) and not self.sorting:
                        self.shuffle_i = (
                            self.shuffle_i + (1 if k == pygame.K_w else -1)
                        ) % len(self.shuffle_types)
                        self.reset_stats()
                        self.shuffle()
                elif e.type == pygame.MOUSEBUTTONDOWN:
                    mx, my = e.pos
                    if self.sd_rect.collidepoint(mx, my):
                        self.drag_delay = True
                    if self.sz_rect.collidepoint(mx, my):
                        self.drag_size = True
                elif e.type == pygame.MOUSEBUTTONUP:
                    self.drag_delay = self.drag_size = False
                elif e.type == pygame.MOUSEMOTION:
                    mx, _ = e.pos
                    if self.drag_delay:
                        rel = min(max(mx - self.sd_rect.x, 0), self.sd_rect.width)
                        frac = rel / self.sd_rect.width
                        self.delay_ms = int(
                            self.min_delay_ms
                            + frac * (self.max_delay_ms - self.min_delay_ms)
                        )
                        self.delay = self.delay_ms / 1000.0
                    if self.drag_size and not self.sorting:
                        rel = min(max(mx - self.sz_rect.x, 0), self.sz_rect.width)
                        frac = rel / self.sz_rect.width
                        self.size = int(
                            self.min_size + frac * (self.max_size - self.min_size)
                        )
                        self.shuffle()
            if not self.sorting:
                self.draw()
            self.clock.tick(60)
        pygame.quit()


if __name__ == "__main__":
    SortingVisualizer().mainloop()
