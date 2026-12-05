class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preMap = collections.defaultdict(list) #{0: [1]}

        for course, prereq in prerequisites:
            preMap[course].append(prereq)
        seen = set()

        def dfs(course):
            if course in seen:
                return False #cycle
            if preMap[course] == []:
                return True 
            seen.add(course)

            for prereq in preMap[course]:
                if dfs(prereq) == False:
                    return False
            seen.remove(course)
            preMap[course] = []
            return True
        for course in range(numCourses):
            if dfs(course) == False:
                return False
        return True


