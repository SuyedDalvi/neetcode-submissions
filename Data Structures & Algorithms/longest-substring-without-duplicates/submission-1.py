class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left=0
        substr=set()
        res=0
        for r in range(len(s)):
            while(s[r] in substr):
                substr.remove(s[left])
                left += 1
            substr.add(s[r])
            res=max(res, r-left+1)

        print(substr)
        return res