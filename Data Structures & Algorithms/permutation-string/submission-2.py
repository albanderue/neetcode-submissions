class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False
        dic1, dic2 = {}, {}
        for car in s1:
            if car in dic1:
                dic1[car]+=1
            else:
                dic1[car]=1
        for i in range(len(s2)):
            if s2[i] in dic2:
                dic2[s2[i]]+=1
            else:
                dic2[s2[i]]=1
            if i >= len(s1):
                a = i-len(s1)
                dic2[s2[a]]-=1
                if dic2[s2[a]]==0:
                    del dic2[s2[a]]
            if dic1 == dic2:
                return True
        return False