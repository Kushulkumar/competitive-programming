class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        i = 0
        result = 0
        length = len(s)
        while i < length:
            if i + 1 < length:
                if s[i] == 'I' and s[i+1] == 'V':
                    result -= 2
                if s[i] == 'I' and s[i+1] == 'X':
                    result -= 2
                if s[i] == 'X' and s[i+1] == 'C':
                    result -= 20
                if s[i] == 'C' and s[i+1] == 'M':
                    result -= 200
                if s[i] == 'C' and s[i+1] == 'D':
                    result -= 200
                if s[i] == 'X' and s[i+1] == 'L':
                    result -= 20
            
            # Base value logic
            if s[i] == 'I':
                result += 1
            elif s[i] == 'V':
                result += 5
            elif s[i] == 'X':
                result += 10
            elif s[i] == 'L':
                result += 50
            elif s[i] == 'C':
                result += 100
            elif s[i] == 'D':
                result += 500
            elif s[i] == 'M':
                result += 1000
                
            i += 1
            
        return result
