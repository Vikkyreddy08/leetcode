
from collections import deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):

        # Step 1: Assign separate groups to ungrouped items
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Step 2: Create graphs
        item_graph = [[] for _ in range(n)]
        group_graph = [[] for _ in range(m)]

        item_indegree = [0] * n
        group_indegree = [0] * m

        # Step 3: Build both graphs
        for i in range(n):
            for prev in beforeItems[i]:

                item_graph[prev].append(i)
                item_indegree[i] += 1

                # Add group dependency only if groups differ
                if group[prev] != group[i]:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        # Step 4: Topological sort for items
        def topo_sort(graph, indegree, size):

            queue = deque()

            for i in range(size):
                if indegree[i] == 0:
                    queue.append(i)

            result = []

            while queue:
                node = queue.popleft()
                result.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            if len(result) == size:
                return result

            return []

        # Step 5: Sort groups
        sorted_groups = topo_sort(
            group_graph, group_indegree, m
        )

        if not sorted_groups:
            return []

        # Step 6: Sort individual items
        sorted_items = topo_sort(
            item_graph, item_indegree, n
        )

        if not sorted_items:
            return []

        # Step 7: Collect items group by group
        group_items = [[] for _ in range(m)]

        for item in sorted_items:
            group_items[group[item]].append(item)

        answer = []

        for g in sorted_groups:
            answer.extend(group_items[g])

        return answer
