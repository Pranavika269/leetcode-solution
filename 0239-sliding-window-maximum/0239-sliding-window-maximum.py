
class Solution:
    def maxSlidingWindow(self, nums, k):

        dq = deque()
        ans = []

        for i in range(len(nums)):

            # Remove out-of-window indices
            while dq and dq[0] <= i - k:
                dq.popleft()

            # Maintain decreasing order
            while dq and nums[dq[-1]] <= nums[i]:
                dq.pop()

            dq.append(i)

            # Window formed
            if i >= k - 1:
                ans.append(nums[dq[0]])

        return ans