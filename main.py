import sys, os


def solve(N, grid, cons):
    # Flatten relationships into parallel arrays for the hot path.
    nrel = [0] * (N * N)
    rel_idx = [[] for _ in range(N * N)]
    rel_sign = [[] for _ in range(N * N)]
    for (r1, c1, r2, c2) in cons:
        a = r1 * N + c1
        b = r2 * N + c2
        rel_idx[a].append(b)
        rel_sign[a].append(1)
        rel_idx[b].append(a)
        rel_sign[b].append(-1)

    solved = [0] * (N * N)
    row_used = [0] * N
    col_used = [0] * N
    empt = []
    for r in range(N):
        for c in range(N):
            v = grid[r][c]
            p = r * N + c
            if v:
                solved[p] = v
                row_used[r] |= 1 << v
                col_used[c] |= 1 << v
            else:
                empt.append(p)

    full = 0
    for v in range(1, N + 1):
        full |= 1 << v

    def domain(p):
        r = p // N
        c = p - r * N
        mask = full & ~row_used[r] & ~col_used[c]
        if mask:
            for k in range(len(rel_idx[p])):
                q = rel_idx[p][k]
                w = solved[q]
                if w:
                    if rel_sign[p][k] > 0:
                        mask &= (1 << w) - 1
                    else:
                        mask &= ~((1 << (w + 1)) - 1)
                    if not mask:
                        return 0
        return mask & full

    def bt(k):
        if k == len(empt):
            return True
        best = -1
        bestc = 10 ** 9
        bestv = 0
        for i in range(k, len(empt)):
            p = empt[i]
            m = domain(p)
            if m == 0:
                return False
            cnt = bin(m).count("1")
            if cnt < bestc:
                bestc = cnt
                best = i
                bestv = m
                if cnt == 1:
                    break
        empt[k], empt[best] = empt[best], empt[k]
        p = empt[k]
        r = p // N
        c = p - r * N
        m = bestv
        while m:
            low = m & -m
            v = low.bit_length() - 1
            m ^= low
            solved[p] = v
            row_used[r] |= low
            col_used[c] |= low
            if bt(k + 1):
                return True
            solved[p] = 0
            row_used[r] &= ~low
            col_used[c] &= ~low
        empt[k], empt[best] = empt[best], empt[k]
        return False

    bt(0)
    return [solved[r * N:(r + 1) * N] for r in range(N)]


def parse(buf):
    it = iter(buf.split())
    T = int(next(it))
    out = []
    for _ in range(T):
        N = int(next(it))
        K = int(next(it))
        g = [[int(next(it)) for _ in range(N)] for _ in range(N)]
        cons = [(int(next(it)), int(next(it)), int(next(it)), int(next(it))) for _ in range(K)]
        out.append((N, g, cons))
    return out


def render(puzzles):
    chunks = []
    for (N, g, cons) in puzzles:
        s = solve(N, g, cons)
        chunks.append("\n".join(" ".join(str(x) for x in row) for row in s))
    return "\n".join(chunks) + "\n"


def main():
    ind, outd = "/input", "/output"
    if not os.path.isdir(ind):
        sys.stdout.write(render(parse(sys.stdin.read())))
        return
    os.makedirs(outd, exist_ok=True)
    for name in sorted(os.listdir(ind)):
        if not name.endswith(".in"):
            continue
        buf = open(os.path.join(ind, name)).read()
        with open(os.path.join(outd, name[:-3] + ".out"), "w") as f:
            f.write(render(parse(buf)))


main()
