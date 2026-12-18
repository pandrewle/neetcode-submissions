class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # Map each course to its prerequisites
        preMap = {i: [] for i in range(numCourses)}
        for crs, prereq in prerequisites:
            preMap[crs].append(prereq)

        # Store all courses along current DFS path
        visiting = set()

        def dfs(crs):
            if crs in visiting:
                # Cycle detected
                return False
            if preMap[crs] == []:
                return True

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