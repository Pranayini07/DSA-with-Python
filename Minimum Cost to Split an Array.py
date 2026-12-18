class Solution:
    def minCost(self, nums: List[int], k: int) -> int:
        
        @cache
        def dp(i):

            if i == len(nums):
                return 0

            min_cost = float('inf')
            hm = defaultdict(int)
            count = 0

            for j in range(i,len(nums)):
                hm[nums[j]] += 1
                
                if hm[nums[j]] == 2:
                    count += 2
                
                elif hm[nums[j]] > 2:
                    count += 1

                importance_value = k + count

                if importance_value >= min_cost :
                    break

                min_cost = min( importance_value + dp(j+1)  , min_cost )
                
            return min_cost

        return dp(0) 
