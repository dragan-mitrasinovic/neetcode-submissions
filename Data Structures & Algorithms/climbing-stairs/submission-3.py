class Solution:
    def climbStairs(self, n: int) -> int:
        ways_to_prev_step = [1, 1] # step 0 and step 1

        for i in range(2, n + 1):
            last_step = ways_to_prev_step[1]
            ways_to_prev_step[1] += ways_to_prev_step[0]
            ways_to_prev_step[0] = last_step
        
        return ways_to_prev_step[1]