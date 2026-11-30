class Solution:
    def canPartitionKSubsets(self, nums: list[int], k: int) -> bool:
        if sum(nums) % k: return False
        subset_total = sum(nums) // k
        subset_sums = [0] * k
        nums.sort(reverse=True)

        def backtrack(i):
            if i == len(nums):
                return True
            
            seen = set()

            for j in range(k):
                if subset_sums[j] in seen:
                    continue
                if subset_sums[j] + nums[i] <= subset_total:
                    seen.add(subset_sums[j])
                    subset_sums[j] += nums[i]
                    if backtrack(i + 1):
                        return True
                    subset_sums[j] -= nums[i]
            return False
            
        return backtrack(0)