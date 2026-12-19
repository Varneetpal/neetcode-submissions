class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        seen = set()
        max_strLen = 0
        
        for right in range(len(s)):
            
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
            
        
            seen.add(s[right])
            max_strLen = max(max_strLen, right-left+1)

            right += 1
            
                
        return max_strLen
