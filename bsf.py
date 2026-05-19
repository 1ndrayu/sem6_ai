graph = {
    'a':['b', 'c'],
    'b':['Z'],
    'c':['X'],
    'X':['Z'],
    'Z':[]
}

h = {'a': 5, 'b': 10, 'c': 5, 'X': 1, 'Z': 1}

from collections import deque

print(f"Graph:\n{graph}")
print(f"Heuristics\n{h}")
print()

def bfs(g,s):
    print("BFS Traversal:")

    v=set()
    q = deque([s])
    v.add(s)
    
    while q:
        node = q.popleft()
        print(node, end=" ")

        for x in g[node]:
            if x not in v:
                v.add(x)
                q.append(x)

bfs(graph, 'a')

####

def dfs(g, s):
    print("\n\nDFS Traversal:")
    
    stack = [s]
    v = set()

    while stack:
        node = stack.pop()
        
        if node not in v:
            print(node, end=" ")
            v.add(node)
            
            for x in reversed(g[node]):
                if x not in v:
                    stack.append(x)

dfs(graph,'a')

####

import heapq

def Bfs(g, s, f):
    print("\n\nBest-First Search Traversal:")
    
    q = [(h[s], s)]
    v = set()

    while q:
        cost, node = heapq.heappop(q)
        
        if node not in v:
            print(node, end=" ")
            v.add(node)

            if node == f:
                print(f"\nTarget '{f}' reached.")
                return
            
            for x in g[node]:
                if x not in v:
                    heapq.heappush(q, (h[x], x))

Bfs(graph, 'a', 'Z')
