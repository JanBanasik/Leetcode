from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        adj = defaultdict(list)

        for a, b in pairs:
            adj[a].append(b)
            adj[b].append(a)
        
        visited = set()
        result = list(s)

        for i in range(len(s)):
            if i in visited:
                continue
            
            component = []
            stack = [i]
            visited.add(i)

            while stack:
                node = stack.pop()
                component.append(node)

                for neighbour in adj[node]:
                    if neighbour not in visited:
                        visited.add(neighbour)
                        stack.append(neighbour)
            
            chars = sorted(s[j] for j in component)
            
            for j, char in zip(sorted(component), chars):
                result[j] = char
        return "".join(result)