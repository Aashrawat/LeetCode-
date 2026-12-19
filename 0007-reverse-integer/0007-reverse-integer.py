class Solution(object):
    def reverse(self, x):
        """
        :type x: int
        :rtype: int
        """
        INT_MAX = 2147483647
        INT_MIN = -2147483648

        if x == INT_MIN:
            return 0

        sign = -1 if x < 0 else 1
        x = abs(x)
        result = 0

        while x != 0:
            digit = x % 10
            x //= 10

            # Check overflow before multiplying
            if result > INT_MAX // 10 or (
                result == INT_MAX // 10 and digit > 7
            ):
                return 0

            result = result * 10 + digit

        return sign * result