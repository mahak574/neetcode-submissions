class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False

        parent = list(range(n))
        rank = [0] * n

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]] 
                x = parent[x]
            return x

        def union(a, b):
            rootA, rootB = find(a), find(b)
            if rootA == rootB:
                return False 

            if rank[rootA] < rank[rootB]:
                parent[rootA] = rootB
            elif rank[rootA] > rank[rootB]:
                parent[rootB] = rootA
            else:
                parent[rootB] = rootA
                rank[rootA] += 1
            return True

        for a, b in edges:
            if not union(a, b):
                return False  

        return True  
        # The code defines a class `Solution` with a method `validTree` that checks if a given graph is a valid tree. A valid tree must have exactly `n - 1` edges and be fully connected without cycles.
        #