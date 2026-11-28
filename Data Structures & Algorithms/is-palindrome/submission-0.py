"""
use 2 pointer approach, left pointer tracking from the start of the string and a right pointer tracking from the end of the string.
before traversing the string, convert the string to lower case, and strip of all the spaces.
loop the string until the left pointer meets right pointer. when left and right meet it indicates the string is a palindrome. 
while looping skip the pointer if the character pointed by the pointer is not alphanum. if the char at left/right is alphanum but do not match then terminate the loop because the string is not a palindrome
"""
class Solution:
    def isPalindrome(self, s: str) -> bool:

        s= s.lower().replace(" ", "")
        left=0
        right=len(s)-1
        while(left < right):
            if not s[left].isalnum() :
                left += 1
                continue
            if not s[right].isalnum() :
                right -= 1
                continue
            
            if(s[left] != s[right]):
                return False
            
            left +=1
            right -=1
        return True
        


        