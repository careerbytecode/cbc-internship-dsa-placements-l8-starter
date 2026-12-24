"""Practice judge of the Coding & DSA for Placements internship, Level 2 Explorer (CareerByteCode). Plain Python 3, offline.
Level 1 covered the basics. Level 2 is the medium round most product companies ask: prefix sums, bigger windows, binary
search on the answer, heaps, monotonic stacks, backtracking, trees, tries, weighted graphs, union-find, DP and bits.
Every set (1-20) is its own placement drive with its own hidden cases. check(fn, name, MY_SET) runs 25 hidden cases.
The reference answers are inside this file (mostly slow brute force on purpose); solve first, read them only after."""
import copy, heapq, itertools, random
from collections import Counter, deque

DRIVES = ["Nova Tech", "Bluepeak Systems", "Orbit Labs", "Kaveri Software", "Lotus Digital", "Pinecone Data", "Riverstone IT",
          "Sunrise Infotech", "Coral Cloud", "Indigo Apps", "Maple Analytics", "Zenith Soft", "Banyan Networks", "Falcon Code",
          "Quartz Solutions", "Marigold Tech", "Summit Logic", "Neem Systems", "Harbor Labs", "Aster Works"]
CITIES = ["Chennai", "Madurai", "Bengaluru", "Coimbatore", "Pune", "Hyderabad", "Kochi", "Mumbai", "Delhi", "Jaipur",
          "Lucknow", "Kolkata", "Ahmedabad", "Mysuru", "Trichy", "Chandigarh", "Indore", "Goa", "Vizag", "Puducherry"]


def shop(s):
    s = max(1, min(20, int(s)))
    return {"set": s, "biz": DRIVES[s - 1], "city": CITIES[s - 1], "kind": "practice placement coding round, medium level"}


def _ints(r, n, lo=-20, hi=20): return [r.randint(lo, hi) for _ in range(n)]
def _word(r, n, abc="abcde"): return "".join(r.choice(abc) for _ in range(n))
def _tree(r, n=None):
    n = r.randint(0, 9) if n is None else n
    vals = [r.randint(-9, 9) for _ in range(n)]
    out = []
    for i, v in enumerate(vals):                  # a level-order list with some holes (None)
        out.append(None if i and r.random() < 0.2 else v)
    while out and out[-1] is None: out.pop()
    return out


class TreeNode:
    def __init__(self, val, left=None, right=None): self.val, self.left, self.right = val, left, right


def build(vals):
    """A tree from a level-order list like [1, 2, 3, None, 4] (None = no node). Same as LeetCode."""
    if not vals or vals[0] is None: return None
    root = TreeNode(vals[0]); q = deque([root]); i = 1
    while q and i < len(vals):
        n = q.popleft()
        if i < len(vals) and vals[i] is not None: n.left = TreeNode(vals[i]); q.append(n.left)
        i += 1
        if i < len(vals) and vals[i] is not None: n.right = TreeNode(vals[i]); q.append(n.right)
        i += 1
    return root


# ---------- reference answers (read only after you solve) ----------
def _sub_k(a, k): return sum(1 for i in range(len(a)) for j in range(i, len(a)) if sum(a[i:j + 1]) == k)
def _eq_idx(a):
    for i in range(len(a)):
        if sum(a[:i]) == sum(a[i + 1:]): return i
    return -1
def _zero_len(a): return max([j - i + 1 for i in range(len(a)) for j in range(i, len(a)) if sum(a[i:j + 1]) == 0] or [0])
def _range_sums(a, qs): return [sum(a[l:r + 1]) for l, r in qs]
def _min_len(a, t): return min([j - i + 1 for i in range(len(a)) for j in range(i, len(a)) if sum(a[i:j + 1]) >= t] or [0])
def _replace(s, k): return max([j - i for i in range(len(s)) for j in range(i + 1, len(s) + 1) if (j - i) - max(Counter(s[i:j]).values()) <= k] or [0])
def _distinct_win(a, k): return [len(set(a[i:i + k])) for i in range(len(a) - k + 1)]
def _ones_k(a, k): return max([j - i for i in range(len(a)) for j in range(i, len(a) + 1) if a[i:j].count(0) <= k] or [0])
def _hours(p, v): return sum(-(-x // v) for x in p)
def _koko(p, h): return next(v for v in range(1, max(p) + 1) if _hours(p, v) <= h)
def _days_for(w, c):
    d, cur = 1, 0
    for x in w:
        if cur + x > c: d += 1; cur = 0
        cur += x
    return d
def _ship(w, d): return next(c for c in range(max(w), sum(w) + 1) if _days_for(w, c) <= d)
def _split(a, k): return min(max(sum(p) for p in parts) for parts in _parts(a, k))
def _parts(a, k):
    for cut in itertools.combinations(range(1, len(a)), k - 1):
        idx = (0,) + cut + (len(a),); yield [a[idx[i]:idx[i + 1]] for i in range(k)]
def _cows(p, c): p = sorted(p); return max(min(b - a for a, b in zip(q, q[1:])) for q in itertools.combinations(p, c))
def _closest(pts, k): return sorted(pts, key=lambda p: (p[0] * p[0] + p[1] * p[1], p))[:k]
def _stones(a):
    a = sorted(a)
    while len(a) > 1:
        y, x = a.pop(), a.pop()
        if y != x: a.append(y - x); a.sort()
    return a[0] if a else 0
def _topk_words(ws, k): c = Counter(ws); return sorted(c, key=lambda w: (-c[w], w))[:k]
def _medians(a): return [sorted(a[:i + 1])[i // 2] for i in range(len(a))]
def _hist(h): return max([min(h[i:j + 1]) * (j - i + 1) for i in range(len(h)) for j in range(i, len(h))] or [0])
def _temps(t): return [next((j - i for j in range(i + 1, len(t)) if t[j] > t[i]), 0) for i in range(len(t))]
def _winmax(a, k): return [max(a[i:i + k]) for i in range(len(a) - k + 1)]
def _decode(s):
    while "[" in s:
        j = s.index("]"); i = s.rindex("[", 0, j); n = i
        while n > 0 and s[n - 1].isdigit(): n -= 1
        s = s[:n] + s[i + 1:j] * int(s[n:i]) + s[j + 1:]
    return s
def _perms(a): return sorted(set(itertools.permutations(a)))
def _combo(c, t):
    out = set()
    def go(start, left, path):
        if left == 0: out.add(tuple(path)); return
        for i in range(start, len(c)):
            if c[i] <= left: go(i, left - c[i], path + [c[i]])
    go(0, t, []); return sorted(out)
def _queens(n): return sum(1 for p in itertools.permutations(range(n)) if all(abs(p[i] - p[j]) != j - i for i in range(n) for j in range(i + 1, n)))
def _wsearch(g, w):
    n, m = len(g), len(g[0])
    def go(i, j, k, used):
        if k == len(w): return True
        for di, dj in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            a, b = i + di, j + dj
            if 0 <= a < n and 0 <= b < m and (a, b) not in used and g[a][b] == w[k] and go(a, b, k + 1, used | {(a, b)}): return True
        return False
    return any(g[i][j] == w[0] and go(i, j, 1, {(i, j)}) for i in range(n) for j in range(m)) if w else True
def _nodes(t):
    out = []
    def go(n):
        if n: out.append(n); go(n.left); go(n.right)
    go(t); return out
def _h(n): return 0 if n is None else 1 + max(_h(n.left), _h(n.right))
def _diam(v): return max([_h(n.left) + _h(n.right) for n in _nodes(build(v))] or [0])
def _bal(v): return all(abs(_h(n.left) - _h(n.right)) <= 1 for n in _nodes(build(v)))
def _right(v):
    t = build(v); out = []; lvl = [t] if t else []
    while lvl: out.append(lvl[-1].val); lvl = [c for n in lvl for c in (n.left, n.right) if c]
    return out
def _mps(v):
    t = build(v)
    if t is None: return 0
    def down(n): return 0 if n is None else n.val + max(0, down(n.left), down(n.right))
    return max(n.val + max(0, down(n.left)) + max(0, down(n.right)) for n in _nodes(t))
def _find(t, p): return [i for i in range(len(t) - len(p) + 1) if t[i:i + len(p)] == p] if p else []
def _lcp(ws):
    if not ws: return ""
    s = min(ws, key=len)
    for i in range(len(s)):
        if any(w[i] != s[i] for w in ws): return s[:i]
    return s
def _distinct_sub(s): return len({s[i:j] for i in range(len(s)) for j in range(i + 1, len(s) + 1)})
def _auto(ws, p): return sorted({w for w in ws if w.startswith(p)})[:3]
def _dij(n, edges, src):
    d = [10 ** 9] * n; d[src] = 0
    for _ in range(n):
        for u, v, w in edges:
            if d[u] + w < d[v]: d[v] = d[u] + w
    return [x if x < 10 ** 9 else -1 for x in d]
def _topo(n, edges):
    ind = [0] * n; g = [[] for _ in range(n)]
    for u, v in edges: g[u].append(v); ind[v] += 1
    out = []; avail = sorted(i for i in range(n) if ind[i] == 0)
    while avail:
        u = avail.pop(0); out.append(u)
        for v in g[u]:
            ind[v] -= 1
            if ind[v] == 0: avail.append(v); avail.sort()
    return out if len(out) == n else []
def _bip(n, edges):
    for mask in range(1 << n):
        if all(((mask >> u) & 1) != ((mask >> v) & 1) for u, v in edges): return True
    return False
def _rot(g):
    g = [r[:] for r in g]; t = 0
    while True:
        rot = [(i, j) for i in range(len(g)) for j in range(len(g[0])) if g[i][j] == 2]
        new = {(a, b) for i, j in rot for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)) if 0 <= a < len(g) and 0 <= b < len(g[0]) and g[a][b] == 1}
        if not new: break
        for a, b in new: g[a][b] = 2
        t += 1
    return -1 if any(1 in r for r in g) else t
def _comps(n, edges):
    p = list(range(n))
    def f(x):
        while p[x] != x: x = p[x]
        return x
    for u, v in edges: p[f(u)] = f(v)
    return len({f(i) for i in range(n)})
def _prov(m): return _comps(len(m), [(i, j) for i in range(len(m)) for j in range(len(m)) if m[i][j]])
def _redund(edges):
    for k in range(len(edges)):
        if _comps_edges(edges[:k + 1]) : return list(edges[k])
    return []
def _comps_edges(es):
    nodes = sorted({x for e in es for x in e}); idx = {x: i for i, x in enumerate(nodes)}
    return len(es) - (len(nodes) - _comps(len(nodes), [(idx[u], idx[v]) for u, v in es])) > 0
def _mst(n, edges):
    best = None
    for k in range(n - 1, len(edges) + 1) if n > 1 else [0]:
        for sub in itertools.combinations(edges, n - 1):
            if _comps(n, [(u, v) for u, v, w in sub]) == 1:
                s = sum(w for u, v, w in sub); best = s if best is None or s < best else best
        break
    return 0 if n <= 1 else (best if best is not None else -1)
def _earliest(n, logs):
    for t, u, v in sorted(logs):
        if _comps(n, [(a, b) for tt, a, b in logs if tt <= t]) == 1: return t
    return -1 if n > 1 else 0
def _rob(a): return max([sum(a[i] for i in c) for k in range(len(a) + 1) for c in itertools.combinations(range(len(a)), k) if all(y - x > 1 for x, y in zip(c, c[1:]))] or [0])
def _ways(s):
    if not s: return 1
    w = 0
    if s[0] != "0": w += _ways(s[1:])
    if len(s) > 1 and s[0] != "0" and int(s[:2]) <= 26: w += _ways(s[2:])
    return w
def _wbreak(s, ws): return s == "" or any(s.startswith(w) and _wbreak(s[len(w):], ws) for w in ws if w)
def _jumps(a):
    n = len(a); d = [0] + [None] * (n - 1)
    for i in range(n):
        if d[i] is None: continue
        for j in range(i + 1, min(n, i + a[i] + 1)):
            if d[j] is None or d[i] + 1 < d[j]: d[j] = d[i] + 1
    return d[-1] if d[-1] is not None else -1
def _edit(a, b):
    if not a: return len(b)
    if not b: return len(a)
    if a[0] == b[0]: return _edit(a[1:], b[1:])
    return 1 + min(_edit(a[1:], b), _edit(a, b[1:]), _edit(a[1:], b[1:]))
def _knap(v, w, c): return max(sum(v[i] for i in s) for k in range(len(v) + 1) for s in itertools.combinations(range(len(v)), k) if sum(w[i] for i in s) <= c)
def _minpath(g):
    n, m = len(g), len(g[0]); best = None
    for moves in set(itertools.permutations("R" * (m - 1) + "D" * (n - 1))):
        i = j = 0; s = g[0][0]
        for mv in moves:
            i, j = (i, j + 1) if mv == "R" else (i + 1, j); s += g[i][j]
        best = s if best is None or s < best else best
    return best
def _lps(s):
    best = 0
    for k in range(len(s) + 1):
        for c in itertools.combinations(s, k):
            if c == c[::-1]: best = max(best, k)
    return best
def _canjump(a): return _jumps(a) != -1
def _gas(g, c):
    n = len(g)
    for s in range(n):
        t = 0
        for k in range(n):
            t += g[(s + k) % n] - c[(s + k) % n]
            if t < 0: break
        else: return s
    return -1
def _erase(iv):
    best = 0
    for k in range(len(iv) + 1):
        for keep in itertools.combinations(sorted(iv), k):
            if all(keep[i][1] <= keep[i + 1][0] for i in range(len(keep) - 1)): best = max(best, k)
    return len(iv) - best
def _cookies(g, s):
    g, s = sorted(g), sorted(s); i = 0
    for x in s:
        if i < len(g) and x >= g[i]: i += 1
    return i
def _single(a): return next(x for x in a if a.count(x) == 1)
def _xorsum(a):
    t = 0
    for k in range(len(a) + 1):
        for c in itertools.combinations(a, k):
            x = 0
            for y in c: x ^= y
            t += x
    return t
def _trap(h): return sum(max(0, min(max(h[:i + 1]), max(h[i:])) - h[i]) for i in range(len(h)))
def _lru(cap, ops):
    from collections import OrderedDict
    d, out = OrderedDict(), []
    for op in ops:
        if op[0] == "get":
            k = op[1]
            if k in d: d.move_to_end(k); out.append(d[k])
            else: out.append(-1)
        else:
            k, v = op[1], op[2]
            if k in d: d.move_to_end(k)
            d[k] = v
            if len(d) > cap: d.popitem(last=False)
    return out
def _kmiss(a, k):
    s, x = set(a), 0
    while k:
        x += 1
        if x not in s: k -= 1
    return x
def _lvp(s):
    def ok(t):
        b = 0
        for ch in t:
            b += 1 if ch == "(" else -1
            if b < 0: return False
        return b == 0
    return max([j - i for i in range(len(s)) for j in range(i + 2, len(s) + 1, 2) if ok(s[i:j])] or [0])


def _graphw(r, n=None):
    n = r.randint(1, 6) if n is None else n
    return (n, [(r.randrange(n), r.randrange(n), r.randint(1, 9)) for _ in range(r.randint(0, 2 * n))] if n > 1 else [], 0)
def _dag(r):
    n = r.randint(1, 6); order = list(range(n)); r.shuffle(order); es = set()
    if n > 1:
        for _ in range(r.randint(0, 2 * n)):
            a, b = sorted(r.sample(range(n), 2)); es.add((order[a], order[b]))
    es = sorted(es)
    if es and r.random() < 0.25: es.append((es[0][1], es[0][0]))   # sometimes a loop: then there is no order
    return (n, [list(e) for e in es])
def _ugraph(r):
    n = r.randint(1, 6); return (n, [list(r.sample(range(n), 2)) for _ in range(r.randint(0, n))] if n > 1 else [])
def _mat(r):
    n = r.randint(1, 6); m = [[0] * n for _ in range(n)]
    for i in range(n):
        m[i][i] = 1
        for j in range(i + 1, n):
            if r.random() < 0.3: m[i][j] = m[j][i] = 1
    return (m,)
def _redcase(r):
    n = r.randint(3, 7); nodes = list(range(1, n + 1)); r.shuffle(nodes)
    es = [[nodes[i], nodes[r.randrange(i)]] for i in range(1, n)]
    a, b = r.sample(range(1, n + 1), 2); es.insert(r.randint(0, len(es)), [a, b]); return (es,)
def _mstcase(r):
    n = r.randint(1, 5); return (n, [[*r.sample(range(n), 2), r.randint(1, 9)] for _ in range(r.randint(0, 6))] if n > 1 else [])
def _logs(r):
    n = r.randint(1, 5); return (n, sorted([[r.randint(1, 50), *r.sample(range(n), 2)] for _ in range(r.randint(0, 6))] if n > 1 else []))
def _rotcase(r):
    n, m = r.randint(1, 4), r.randint(1, 4); return ([[r.choice([0, 1, 1, 2]) for _ in range(m)] for _ in range(n)],)
def _wgrid(r):
    n, m = r.randint(1, 3), r.randint(1, 4); g = [[r.choice("abc") for _ in range(m)] for _ in range(n)]
    return (g, _word(r, r.randint(1, 4), "abc"))
def _intervals(r):
    out = []
    for _ in range(r.randint(0, 6)):
        s = r.randint(0, 12); out.append([s, s + r.randint(1, 5)])
    return (out,)
def _prefix_case(r):
    p = _word(r, r.randint(0, 3), "abc")
    return ([p + _word(r, r.randint(0, 3), "abc") for _ in range(r.randint(1, 5))],)
def _pathgrid(r):
    n, m = r.randint(1, 4), r.randint(1, 4)
    return ([[r.randint(0, 9) for _ in range(m)] for _ in range(n)],)
def _single_case(r):
    b = r.sample(range(50), r.randint(0, 5)); a = b + b + [r.randint(60, 99)]; r.shuffle(a)
    return (a,)
def _lru_case(r):
    ops = []
    for _ in range(r.randint(1, 10)):
        ops.append(["get", r.randint(1, 4)] if r.random() < 0.4 else ["put", r.randint(1, 4), r.randint(1, 99)])
    return (r.randint(1, 3), ops)


PROBLEMS = {  # name: (day, make a case, reference answer)
    "subarray_sum_k": (1, lambda r: (_ints(r, r.randint(0, 10), -3, 5), r.randint(-2, 8)), _sub_k),
    "equilibrium_index": (1, lambda r: (_ints(r, r.randint(1, 8), -3, 6),), _eq_idx),
    "longest_zero_sum": (1, lambda r: (_ints(r, r.randint(0, 10), -4, 4),), _zero_len),
    "range_sums": (1, lambda r: (lambda a: (a, [sorted([r.randrange(len(a)), r.randrange(len(a))]) for _ in range(r.randint(1, 5))]))(_ints(r, r.randint(1, 10))), _range_sums),
    "min_len_at_least": (2, lambda r: (_ints(r, r.randint(0, 10), 1, 9), r.randint(1, 30)), _min_len),
    "char_replacement": (2, lambda r: (_word(r, r.randint(0, 10), "abc"), r.randint(0, 3)), _replace),
    "distinct_in_windows": (2, lambda r: (lambda a: (a, r.randint(1, len(a))))(_ints(r, r.randint(1, 10), 0, 4)), _distinct_win),
    "max_ones_flip_k": (2, lambda r: ([r.choice([0, 1, 1]) for _ in range(r.randint(0, 12))], r.randint(0, 3)), _ones_k),
    "min_eating_speed": (3, lambda r: (lambda p: (p, r.randint(len(p), len(p) + 8)))(_ints(r, r.randint(1, 6), 1, 30)), _koko),
    "ship_capacity": (3, lambda r: (lambda w: (w, r.randint(1, len(w))))(_ints(r, r.randint(1, 7), 1, 15)), _ship),
    "split_array_largest": (3, lambda r: (lambda a: (a, r.randint(1, len(a))))(_ints(r, r.randint(1, 7), 0, 15)), _split),
    "aggressive_cows": (3, lambda r: (lambda p: (p, r.randint(2, len(p))))(r.sample(range(0, 40), r.randint(2, 7))), _cows),
    "k_closest": (4, lambda r: (lambda pts: (pts, r.randint(1, len(pts))))([[r.randint(-6, 6), r.randint(-6, 6)] for _ in range(r.randint(1, 8))]), _closest),
    "last_stone": (4, lambda r: (_ints(r, r.randint(0, 8), 1, 20),), _stones),
    "top_k_words": (4, lambda r: (lambda ws: (ws, r.randint(1, len(set(ws)))))([_word(r, 2, "ab") for _ in range(r.randint(1, 10))]), _topk_words),
    "running_median": (4, lambda r: (_ints(r, r.randint(0, 10)),), _medians),
    "largest_rectangle": (5, lambda r: (_ints(r, r.randint(0, 9), 0, 9),), _hist),
    "daily_temperatures": (5, lambda r: (_ints(r, r.randint(0, 10), 20, 35),), _temps),
    "window_max": (5, lambda r: (lambda a: (a, r.randint(1, len(a))))(_ints(r, r.randint(1, 10))), _winmax),
    "decode_string": (5, lambda r: (r.choice(["3[a]2[bc]", "3[a2[c]]", "2[abc]3[cd]ef", "abc", "", "10[z]", "2[a2[b2[c]]]", f"{r.randint(1, 4)}[{_word(r, 2)}]{_word(r, 2)}"]),), _decode),
    "unique_permutations": (6, lambda r: (_ints(r, r.randint(0, 4), 0, 2),), lambda a: [list(p) for p in _perms(a)]),
    "combination_sum": (6, lambda r: (sorted(set(r.sample(range(2, 9), r.randint(1, 4)))), r.randint(1, 14)), lambda c, t: [list(x) for x in _combo(c, t)]),
    "n_queens": (6, lambda r: (r.randint(1, 7),), _queens),
    "word_search": (6, _wgrid, _wsearch),
    "tree_diameter": (7, lambda r: (_tree(r),), _diam),
    "is_balanced": (7, lambda r: (_tree(r),), _bal),
    "right_view": (7, lambda r: (_tree(r),), _right),
    "max_path_sum": (7, lambda r: (_tree(r, r.randint(1, 9)),), _mps),
    "find_all": (8, lambda r: (_word(r, r.randint(0, 14), "ab"), _word(r, r.randint(1, 3), "ab")), _find),
    "common_prefix": (8, _prefix_case, _lcp),
    "distinct_substrings": (8, lambda r: (_word(r, r.randint(0, 9), "abc"),), _distinct_sub),
    "autocomplete": (8, lambda r: ([_word(r, r.randint(1, 4), "abc") for _ in range(r.randint(0, 9))], _word(r, r.randint(0, 2), "abc")), _auto),
    "dijkstra": (9, _graphw, _dij),
    "topo_sort": (9, _dag, _topo),
    "is_bipartite": (9, _ugraph, _bip),
    "rotting_oranges": (9, _rotcase, _rot),
    "count_provinces": (10, _mat, _prov),
    "redundant_edge": (10, _redcase, _redund),
    "mst_weight": (10, _mstcase, _mst),
    "earliest_connected": (10, _logs, _earliest),
    "house_robber": (11, lambda r: (_ints(r, r.randint(0, 9), 0, 20),), _rob),
    "decode_ways": (11, lambda r: ("".join(r.choice("0122612345") for _ in range(r.randint(0, 8))),), _ways),
    "word_break": (11, lambda r: (_word(r, r.randint(0, 8), "ab"), [_word(r, r.randint(1, 3), "ab") for _ in range(r.randint(1, 4))]), _wbreak),
    "min_jumps": (11, lambda r: (_ints(r, r.randint(1, 9), 0, 3),), _jumps),
    "edit_distance": (12, lambda r: (_word(r, r.randint(0, 6), "abc"), _word(r, r.randint(0, 6), "abc")), _edit),
    "knapsack": (12, lambda r: (lambda n: (_ints(r, n, 1, 20), _ints(r, n, 1, 10), r.randint(0, 25)))(r.randint(0, 7)), _knap),
    "min_path_sum": (12, _pathgrid, _minpath),
    "longest_pal_subseq": (12, lambda r: (_word(r, r.randint(0, 9), "abc"),), _lps),
    "can_jump": (13, lambda r: (_ints(r, r.randint(1, 9), 0, 3),), _canjump),
    "gas_station": (13, lambda r: (lambda n: (_ints(r, n, 0, 6), _ints(r, n, 0, 6)))(r.randint(1, 7)), _gas),
    "erase_overlaps": (13, _intervals, _erase),
    "assign_cookies": (13, lambda r: (_ints(r, r.randint(0, 7), 1, 6), _ints(r, r.randint(0, 7), 1, 6)), _cookies),
    "count_bits": (14, lambda r: (r.randint(0, 40),), lambda n: [bin(i).count("1") for i in range(n + 1)]),
    "single_number": (14, _single_case, _single),
    "is_power_of_two": (14, lambda r: (r.choice([0, 1, 2, 3, 6, 8, 64, 96, 1024, -8, r.randint(-5, 5000)]),), lambda n: n > 0 and bin(n).count("1") == 1),
    "subset_xor_sum": (14, lambda r: (_ints(r, r.randint(0, 6), 1, 20),), _xorsum),
    "trap_water": (15, lambda r: (_ints(r, r.randint(0, 10), 0, 6),), _trap),
    "lru_cache": (15, _lru_case, _lru),
    "kth_missing": (15, lambda r: (sorted(r.sample(range(1, 20), r.randint(0, 8))), r.randint(1, 6)), _kmiss),
    "longest_valid_parens": (15, lambda r: ("".join(r.choice("()") for _ in range(r.randint(0, 12))),), _lvp),
}


def case(name, s, k):
    return PROBLEMS[name][1](random.Random(f"l2-{name}-{int(s)}-{k}"))


def sample(name, s):
    return case(name, s, 0)


def check(fn, name, s, n=25):
    """Runs your function on n hidden cases. Returns (passed, n, first wrong case or None)."""
    ref, ok, wrong = PROBLEMS[name][2], 0, None
    for k in range(n):
        args = case(name, s, k)
        try:
            got = fn(*copy.deepcopy(args))
        except Exception as e:
            got = f"error: {type(e).__name__}"
        want = ref(*copy.deepcopy(args))
        if got == want: ok += 1
        elif wrong is None: wrong = (args, got, want)
    return ok, n, wrong


def report(results):
    full = 0
    for name, (ok, n, wrong) in results:
        full += ok == n
        print(f"{'PASS' if ok == n else 'FAIL'} {name:22s} {ok}/{n} hidden cases")
        if wrong:
            print(f"     first wrong case: input {wrong[0]} -> you gave {wrong[1]!r}, expected {wrong[2]!r}")
    return full
