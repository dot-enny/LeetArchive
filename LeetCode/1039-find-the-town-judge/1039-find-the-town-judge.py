class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        relations = { i : 0 for i in range(1, n + 1) }

        for p1, p2 in trust:
            relations[p1] -= 1
            relations[p2] += 1
        
        for label, point in relations.items():
            if point == n - 1:
                return label
        
        return -1