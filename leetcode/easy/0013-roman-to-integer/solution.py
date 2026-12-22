class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        num = 0
        series = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000
        }
        for i in range(len(s)):
            if i < len(s) - 1 and series[s[i]] < series[s[i + 1]]:
                num -= series[s[i]]
            else:
                num += series[s[i]]
        return num
