class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        valid = []
        adj = [[] for _ in range(numCourses)]
        state = [0] * len(adj)

        for crs, pre in prerequisites:
            adj[crs].append(pre)

        def dfs(course):
            if state[course] == 2:
                return True
            if state[course] == 1:
                return False
            
            state[course] = 1
            for pre in adj[course]:
                if not dfs(pre):
                    return False
            
            state[course] = 2
            valid.append(course)
            return True

        for course in range(numCourses):
            if state[course] == 0:
                if not dfs(course):
                    return []
        
        return valid           