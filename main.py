import os
from heapq import heappush, heappop
from collections import deque

INF = 1 << 62


def dijkstra(s, need, adj, n):
    dist = [INF] * n
    dist[s] = 0
    heap = [(0, s)]
    push = heappush
    pop = heappop
    found = {}
    while heap:
        d, u = pop(heap)
        if d != dist[u]:
            continue
        if u in need:
            need.discard(u)
            found[u] = d
            if not need:
                break
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                push(heap, (nd, v))
    return found


def dial(s, need, adj, n):
    # 0-1-2 BFS (Dial with 3 circular buckets); only valid when max edge weight <= 2.
    dist = [INF] * n
    dist[s] = 0
    buckets = (deque(), deque(), deque())
    buckets[0].append(s)
    found = {}
    cur = 0
    pending = 1
    while pending:
        b = buckets[cur % 3]
        while b:
            u = b.popleft()
            pending -= 1
            if dist[u] != cur:
                continue
            if u in need:
                need.discard(u)
                found[u] = cur
                if not need:
                    return found
            for v, w in adj[u]:
                nd = cur + w
                if nd < dist[v]:
                    dist[v] = nd
                    buckets[nd % 3].append(v)
                    pending += 1
        cur += 1
        while pending and not buckets[cur % 3]:
            cur += 1
    return found


def main():
    names = os.listdir('/input')
    name = names[0]
    for x in names:
        if x.endswith('.in'):
            name = x
            break
    with open('/input/' + name, 'rb') as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]
    adj = [[] for _ in range(n)]
    idx = 3
    maxw = 0
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        adj[u].append((v, w))
        if w > maxw:
            maxw = w
    by_src = {}
    for qi in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        d = by_src.get(s)
        if d is None:
            by_src[s] = {t: [qi]}
        else:
            lst = d.get(t)
            if lst is None:
                d[t] = [qi]
            else:
                lst.append(qi)
    ans = [-1] * q  # unreachable by default; s==t set to 0 below
    use_dial = maxw <= 2
    for s, tmap in by_src.items():
        self_q = tmap.get(s)
        if self_q is not None:
            for qi in self_q:
                ans[qi] = 0
        if m == 0:
            continue  # no edges: every non-self query stays -1
        targets = [t for t in tmap if t != s]
        if not targets:
            continue
        need = set(targets)
        if use_dial:
            found = dial(s, need, adj, n)
        else:
            found = dijkstra(s, need, adj, n)
        for t in targets:
            d = found.get(t, -1)
            for qi in tmap[t]:
                ans[qi] = d
    out_name = name[:-3] + '.out' if name.endswith('.in') else name + '.out'
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + out_name, 'w') as f:
        f.write('\n'.join(map(str, ans)))
        f.write('\n')


main()
