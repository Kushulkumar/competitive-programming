# Palindrome Number

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer `x`, return `true` if `x` is a **palindrome**, and `false` otherwise.

 

Original
Python
 **Example 1:** 

```
Input: x = 121
Output: true
Explanation: 121 reads as 121 from left to right and from right to left.

```

 **Example 2:** 

```
Input: x = -121
Output: false
Explanation: From left to right, it reads -121. From right to left, it becomes 121-. Therefore it is not a palindrome.

```

 **Example 3:** 

```
Input: x = 10
Output: false
Explanation: Reads 01 from right to left. Therefore it is not a palindrome.

```

 

 **Constraints:** 

- `-231 <= x <= 231 - 1`

 

 **Follow up:** Could you solve it without converting the integer to a string?

## Solution

**Language:** Python  
**Runtime:** 19 ms (beats 47.87%)  
**Memory:** 12.2 MB (beats 44.52%)  
**Submitted:** 2026-12-16T18:02:22.571Z  

```py
class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        if x < 0 or (x % 10 == 0 and x != 0):
            return False
        
        reversed_half = 0
        while x > reversed_half:
            reversed_half = reversed_half * 10 + x % 10
            x //= 10
            
        return x == reversed_half or x == reversed_half // 10
```

---

[View on LeetCode](https://leetcode.com/problems/palindrome-number/)