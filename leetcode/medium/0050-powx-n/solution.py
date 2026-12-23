class Solution(object):
    def myPow(self, x, n):
        is_negative = n < 0
        n = abs(n)
        
        result = 1.0
        while n > 0:
            if n % 2 == 1:
                result *= x
            x *= x
            n //= 2
            
        return 1.0 / result if is_negative else result
