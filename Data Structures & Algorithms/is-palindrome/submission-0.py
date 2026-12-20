class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(c.lower() for c in s if c.isalnum())

        end = len(s)-1
        i = 0
        while i < len(s):

            if s[i]==s[end]:
                i+=1
                end-=1
            else:
                return False
        return True

