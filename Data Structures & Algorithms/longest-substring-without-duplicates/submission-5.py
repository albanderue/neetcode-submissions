class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        dic = {}
        maxi, start = 0, 0
        for i, j in enumerate(s):
            if j in dic and start < dic[j]+1:
                start = dic[j]+1       
            dic[s[i]] = i

            maxi = max(i+1-start, maxi)

        return maxi
            
            

