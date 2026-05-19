def nq(n):
    b = [-1] * n
    s = []

    def backtrack(r):
        if r == n:
            s.append(b[:])
            return

        for c in range(n):
            if is_safe(b, r, c):
                b[r] = c       
                backtrack(r + 1)     
                b[r] = -1        

    backtrack(0)
    return s

def is_safe(b, r, c):
    for x in range(r):
        if b[x] == c or abs(b[x] - c) == r - x:
            return False
    return True

###

n = 4
for s in nq(n):
    for c in s:
        print(". " * c + "Q " + ". " * (n - c - 1))
    print()
