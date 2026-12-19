class Solution(object):
    def longestPalindrome(self, s):
        """
        :type s: str
        :rtype: str
        """
        start = 0
        maxLength = 1
        n = len(s)

        for i in range(n):

            # Odd-length palindrome
            left = i
            right = i

            while left >= 0 and right < n and s[left] == s[right]:

                length = right - left + 1

                if length > maxLength:
                    start = left
                    maxLength = length

                left -= 1
                right += 1

            # Even-length palindrome
            left = i
            right = i + 1

            while left >= 0 and right < n and s[left] == s[right]:

                length = right - left + 1

                if length > maxLength:
                    start = left
                    maxLength = length

                left -= 1
                right += 1

        return s[start:start + maxLength]