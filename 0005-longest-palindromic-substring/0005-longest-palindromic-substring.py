class Solution:
    def longestPalindrome(self, s):
        n = len(s)
        ans = ""

        for i in range(n):
            # Check odd length palindrome
            left = right = i

            while left >= 0 and right < n and s[left] == s[right]:
                if right - left + 1 > len(ans):
                    ans = s[left:right + 1]
                left -= 1
                right += 1

            # Check even length palindrome
            left, right = i, i + 1

            while left >= 0 and right < n and s[left] == s[right]:
                if right - left + 1 > len(ans):
                    ans = s[left:right + 1]
                left -= 1
                right += 1

        return ans
        