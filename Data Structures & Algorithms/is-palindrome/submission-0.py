class Solution:
    def isPalindrome(self, s: str) -> bool:
        #converting all uppercase letters into lowercase
     s=s.lower()
     length = len(s)
     left = 0 #start
     right = length-1 #end
     while (left<right):
         #spaces, comma, colon shall be removed
        if not s[left].isalnum():
            left += 1
            continue
        #checking the non-alphanumeric characters from left
        if not s[right].isalnum():
            right -= 1
            continue
        ##checking the non-alphanumeric characters from right
        if s[left] != s[right]:
            return False
        
        #increment pointers
        left = left+ 1
        right = right-1 
        
     return True