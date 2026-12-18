class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preMap = {i: [] for i in range(numCourses)}
        for crs, prereq in prerequisites:
            preMap[crs].append(prereq)

        visiting = set()

        def dfs(crs):
            if crs in visiting:
                return False

            visiting.add(crs)
            for prereq in preMap[crs]:
                if not dfs(prereq):
                    return False
            
            visiting.remove(crs)
            preMap[crs] = []

            return True
        
        for c in range(numCourses):
            if not dfs(c):
                return False
        
        return True