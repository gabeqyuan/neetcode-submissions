class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        output = []
        q = collections.deque() #indicies
        l = 0 
        r = 0

        while r < len(nums):
            while q and nums[q[-1]] < nums[r]: #[1, 2, 3, 8]
                q.pop()
            q.append(r)

            if l > q[0]: #left most index in the queue is passed
                q.popleft()
            
            if (r + 1) >= k:
                output.append(nums[q[0]])
                l += 1
            r += 1

        return output
