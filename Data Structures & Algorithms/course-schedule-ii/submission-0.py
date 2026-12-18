class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        preMap = {i: [] for i in range(numCourses)}
        for crs, prereq in prerequisites:
            preMap[crs].append(prereq)
        
        visiting = set()
        visited = set()
        output = []
        
        def dfs(crs):
            if crs in visiting:
                return False
            if crs in visited:
                return True
            if preMap[crs] == []:
                visited.add(crs)
                output.append(crs)
                return True

            visiting.add(crs)
            for prereq in preMap[crs]:
                if not dfs(prereq):
                    return False
            visiting.remove(crs)
            visited.add(crs)
            output.append(crs)
            preMap[crs] = []

            return True

        for c in range(numCourses):
            if not dfs(c):
                return []
        
        return output