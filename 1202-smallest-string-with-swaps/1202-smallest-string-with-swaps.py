
class Solution:
    def smallestStringWithSwaps(self, s, pairs):

        n = len(s)
        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            rootA = find(a)
            rootB = find(b)

            if rootA != rootB:
                parent[rootA] = rootB

        # Step 1: Connect indices
        for a, b in pairs:
            union(a, b)

        # Step 2: Group characters
        groups = {}

        for i in range(n):
            root = find(i)

            if root not in groups:
                groups[root] = []

            groups[root].append(s[i])

        # Step 3: Sort each group
        for root in groups:
            groups[root].sort(reverse=True)

        # Step 4: Build smallest string
        result = []

        for i in range(n):
            root = find(i)
            result.append(groups[root].pop())

        return "".join(result)
