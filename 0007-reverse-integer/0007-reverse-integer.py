class Solution(object):
    def reverse(self, x):
        sign = -1 if x < 0 else 1
        x = abs(x)
        rev = 0
        limit = 2**31 - 1

        while x:
            x, digit = divmod(x, 10)
            if rev > (limit - digit) // 10:
                return 0
            rev = rev * 10 + digit

        return sign * rev