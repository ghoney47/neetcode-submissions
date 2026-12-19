class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        # run DFS on the dag

        # create adjancency list
        dag = [[] for _ in range(numCourses)]

        for s, t in prerequisites:
            dag[s].append(t)
        
        print(dag)

        # visit set to track where we have been on the dfs
        visit = set()

        # nested function for dfs
        def dfs(v):
            if v in visit:
                return False
            if dag[v] == []:
                return True

            # add the vertex to the set
            visit.add(v)
            # run on all adj to v
            for w in dag[v]: 
                if not dfs(w): return False

            # remove v from visit before going to the next node (so we can have V as some intermediate or sink)
            visit.remove(v)
            
            # because v is a valid course, we can then overwrite its prereqs
            dag[v] = []
            return True

        for crs in range(numCourses):
            if not dfs(crs) : return False
        
        return True
        