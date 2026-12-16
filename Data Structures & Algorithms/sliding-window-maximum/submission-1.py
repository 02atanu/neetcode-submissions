from heapq import heapify_max, heappop

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        if n == k:
            return [max(nums)]
        elif n == 0:
            return []
        
        output = []
        q = deque()
        left = 0

        for right in range(n):
            while q and nums[q[-1]] <= nums[right]:
                q.pop()
                
            q.append(right)

            if q[0] < left:
                q.popleft()

            if (right+1) >= k:
                output.append(nums[q[0]])
                left += 1

        return output