class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        if len(s) == 0:
            return 0
        
        i = 0 # left pointer
        res = 1 
        chars = set()
        chars.add(s[i])
        for j in range(1, len(s)):
            prev_len = len(chars)
            chars.add(s[j])
            while len(chars) - 1 != prev_len:
                # updates i forward only when s[i] == s[j]
                chars.remove(s[i])
                prev_len = len(chars)
                chars.add(s[j])

                i += 1
                
            
            if len(chars) > res: res = len(chars)
        
        return res
                


        
