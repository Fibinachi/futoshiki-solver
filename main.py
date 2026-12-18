import sys, os

def solve(N, grid, cons):
    # cons: list of (r1,c1,r2,c2) meaning grid[r1][c1] < grid[r2][c2]
    # constraint bitmasks per cell pair
    less = [[0]*N for _ in range(N)]   # mask of values this cell must be < than? store as relation list
    # Build adjacency: for each cell, list of (other_r, other_c, sign) sign +1 means self < other
    rel = [[[] for _ in range(N)] for _ in range(N)]
    for (r1,c1,r2,c2) in cons:
        rel[r1][c1].append((r2,c2,1))
        rel[r2][c2].append((r1,c1,-1))

    solved = [[0]*N for _ in range(N)]
    row_used = [0]*N
    col_used = [0]*N
    empties = []
    for r in range(N):
        for c in range(N):
            v = grid[r][c]
            if v:
                solved[r][c] = v
                row_used[r] |= 1 << v
                col_used[c] |= 1 << v
            else:
                empties.append((r,c))
    full = (1 << (N+1)) - 2  # bits 1..N

    # feasibility check for value v at (r,c) given current state
    def ok(r, c, v):
        if row_used[r] & (1 << v): return False
        if col_used[c] & (1 << v): return False
        for (rr, cc, sign) in rel[r][c]:
            w = solved[rr][cc]
            if w:
                if sign > 0:
                    if not (v < w): return False
                else:
                    if not (v > w): return False
        return True

    order = sorted(range(len(empties)), key=lambda i: -len(rel[empties[i][0]][empties[i][1]]))
    empt = [empties[i] for i in order]

    def bt(k):
        if k == len(empt):
            return True
        # choose most-constrained remaining
        best = -1; bestc = None
        for i in range(k, len(empt)):
            r, c = empt[i]
            cand = []
            for v in range(1, N+1):
                if ok(r, c, v): cand.append(v)
            if best < 0 or len(cand) < bestc:
                bestc = len(cand); best = i
                if bestc <= 1: break
        if bestc == 0: return False
        empt[k], empt[best] = empt[best], empt[k]
        r, c = empt[k]
        for v in range(1, N+1):
            if ok(r, c, v):
                solved[r][c] = v; row_used[r] |= 1<<v; col_used[c] |= 1<<v
                if bt(k+1): return True
                solved[r][c] = 0; row_used[r] &= ~(1<<v); col_used[c] &= ~(1<<v)
        empt[k], empt[best] = empt[best], empt[k]
        return False

    bt(0)
    return solved

def main():
    ind, outd = "/input", "/output"
    if not os.path.isdir(ind):
        # local test fallback: read stdin, write stdout
        data = sys.stdin.read().split()
        it = iter(data)
        T = int(next(it))
        outs = []
        for _ in range(T):
            N = int(next(it)); K = int(next(it))
            g = [[int(next(it)) for _ in range(N)] for _ in range(N)]
            cons = [(int(next(it)),int(next(it)),int(next(it)),int(next(it))) for _ in range(K)]
            s = solve(N, g, cons)
            outs.append("\n".join(" ".join(str(x) for x in row) for row in s))
        sys.stdout.write("\n".join(outs) + "\n")
        return
    os.makedirs(outd, exist_ok=True)
    for name in sorted(os.listdir(ind)):
        if not name.endswith(".in"): continue
        toks = open(os.path.join(ind,name)).read().split()
        it = iter(toks)
        T = int(next(it))
        chunks = []
        for _ in range(T):
            N = int(next(it)); K = int(next(it))
            g = [[int(next(it)) for _ in range(N)] for _ in range(N)]
            cons = [(int(next(it)),int(next(it)),int(next(it)),int(next(it))) for _ in range(K)]
            s = solve(N, g, cons)
            chunks.append("\n".join(" ".join(str(x) for x in row) for row in s))
        with open(os.path.join(outd, name[:-3]+".out"),"w") as f:
            f.write("\n".join(chunks) + "\n")

main()
