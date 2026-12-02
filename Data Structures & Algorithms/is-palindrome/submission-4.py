class Solution:
    def isPalindrome(self, s: str) -> bool:
        temp = "".join([i.lower() for i in s if i.isalnum()])
        l,r = 0, len(temp)-1
        while l <= r:
            if temp[l] != temp[r]:
                return False
            l += 1
            r -= 1
        return True