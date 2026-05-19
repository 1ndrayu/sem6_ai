from collections import deque

def solve():
    st = ((1, 2, 3), (4, 0, 6), (7, 5, 8))
    g = ((1, 2, 3), (4, 5, 6), (7, 8, 0))
    q = deque([(st, [st])])
    v = {st}

    while q:
        curr, path = q.popleft()
        if curr == g: return path

        for r in range(3):
            for c in range(3):
                if curr[r][c] == 0:
                    break
            if curr[r][c] == 0: break

        for dr, dc in [(-1,0), (1,0), (0,-1), (0,1)]:
            nr, nc = r + dr, c + dc
            
            if 0 <= nr < 3 and 0 <= nc < 3:
                m = [list(row) for row in curr]
                m[r][c], m[nr][nc] = m[nr][nc], m[r][c]

                nxt = tuple(tuple(row) for row in m)

                if nxt not in v:
                    v.add(nxt)
                    q.append((nxt, path + [nxt]))

for s in solve():
    for row in s:
        print(row)
    print("---")
    
