# Roman to Integer

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Roman numerals are represented by seven different symbols: `I`, `V`, `X`, `L`, `C`, `D` and `M`.

```
Symbol Value
I 1
V 5
X 10
L 50
C 100
D 500
M 1000
```

For example, `2` is written as `II` in Roman numeral, just two ones added together. `12` is written as `XII`, which is simply `X + II`. The number `27` is written as `XXVII`, which is `XX + V + II`.

Roman numerals are usually written largest to smallest from left to right. However, the numeral for four is not `IIII`. Instead, the number four is written as `IV`. Because the one is before the five we subtract it making four. The same principle applies to the number nine, which is written as `IX`. There are six instances where subtraction is used:

- `I` can be placed before `V` (5) and `X` (10) to make 4 and 9. 
- `X` can be placed before `L` (50) and `C` (100) to make 40 and 90. 
- `C` can be placed before `D` (500) and `M` (1000) to make 400 and 900.

Given a roman numeral, convert it to an integer.

 

Original
Python
 **Example 1:** 

```
Input: s = "III"
Output: 3
Explanation: III = 3.

```

 **Example 2:** 

```
Input: s = "LVIII"
Output: 58
Explanation: L = 50, V= 5, III = 3.

```

 **Example 3:** 

```
Input: s = "MCMXCIV"
Output: 1994
Explanation: M = 1000, CM = 900, XC = 90 and IV = 4.

```

 

 **Constraints:** 

- `1 <= s.length <= 15`
- `s` contains only the characters `('I', 'V', 'X', 'L', 'C', 'D', 'M')`.
- It is **guaranteed**  that `s` is a valid roman numeral in the range `[1, 3999]`.

## Solution

**Language:** Python  
**Runtime:** 22 ms (beats 5.62%)  
**Memory:** 12.1 MB (beats 76.30%)  
**Submitted:** 2026-12-16T17:55:51.283Z  

```py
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

```

---

[View on LeetCode](https://leetcode.com/problems/roman-to-integer/)