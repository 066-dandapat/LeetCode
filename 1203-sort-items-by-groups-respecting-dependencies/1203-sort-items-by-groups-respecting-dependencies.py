
class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
        """
        :type n: int
        :type m: int
        :type group: List[int]
        :type beforeItems: List[List[int]]
        :rtype: List[int]
        """

        # Assign unique groups to ungrouped items
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Create graphs and indegree arrays
        groupGraph = [[] for _ in range(m)]
        itemGraph = [[] for _ in range(n)]

        groupIndegree = [0] * m
        itemIndegree = [0] * n

        for i in range(n):
            for prev in beforeItems[i]:
                if group[i] == group[prev]:
                    itemGraph[prev].append(i)
                    itemIndegree[i] += 1
                else:
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1

        # Topological sort helper
        def topoSort(graph, indegree):
            queue = []

            for i in range(len(indegree)):
                if indegree[i] == 0:
                    queue.append(i)

            result = []

            while queue:
                node = queue.pop(0)
                result.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        queue.append(nei)

            if len(result) != len(indegree):
                return []

            return result

        # Sort groups
        groupOrder = topoSort(groupGraph, groupIndegree)

        if not groupOrder:
            return []

        # Sort items
        itemOrder = topoSort(itemGraph, itemIndegree)

        if not itemOrder:
            return []

        # Collect items by group
        groupItems = [[] for _ in range(m)]

        for item in itemOrder:
            groupItems[group[item]].append(item)

        # Build final answer
        ans = []

        for g in groupOrder:
            ans.extend(groupItems[g])

        return ans
