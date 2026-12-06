class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        subset = []
        #dfs backtracking using indicies
        def dfs(i):
            if i >= len(nums):
                result.append(subset.copy())
                return 
            
            #include nums[i]
            subset.append(nums[i])
            dfs(i + 1)

            #don't include 
            subset.pop()
            dfs(i + 1)

        
        dfs(0)
        return result
        
                 

