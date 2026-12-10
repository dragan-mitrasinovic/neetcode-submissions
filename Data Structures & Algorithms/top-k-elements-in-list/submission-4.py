class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqs = [[] for _ in range(len(nums) + 1)]
        counter = Counter(nums)

        for num, freq in counter.items():
            freqs[freq].append(num)

        output = []
        for same_freq_nums in reversed(freqs):
            if not same_freq_nums:
                continue
            
            if len(same_freq_nums) < k:
                output.extend(same_freq_nums)
                k -= len(same_freq_nums)
            elif len(same_freq_nums) == k:
                output.extend(same_freq_nums)
                return output
            else:
                output.extend(same_freq_nums[0:k])
                return output
        
        return output