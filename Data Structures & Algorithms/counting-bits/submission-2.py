class Solution:
    def countBits(self, n: int) -> List[int]:
        if n == 0:
            return [0]

        output = [0, 1]

        for i in range(2, n + 1):
            output.append(output[i // 2] + i % 2)
        
        return output