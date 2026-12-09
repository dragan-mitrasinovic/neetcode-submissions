class Solution:
    def isHappy(self, n: int) -> bool:
        appeared = set()

        while n not in appeared:
            appeared.add(n)
            new_n = 0

            while n:
                last_digit = n % 10
                new_n += last_digit ** 2
                n //= 10
            
            n = new_n
        
        return n == 1