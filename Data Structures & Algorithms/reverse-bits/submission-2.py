class Solution:
    def reverseBits(self, n: int) -> int:
        result = 0

        for i in range(32):
            last_bit = n & 0x1
            n >>= 1
            result <<= 1
            result |= last_bit
            
        
        return result