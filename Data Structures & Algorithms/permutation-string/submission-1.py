class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False
        dic1 = {}
        for car in s1:
            if car in dic1:
                dic1[car]+=1
            else:
                dic1[car]=1
        for i in range(len(s2)-len(s1)+1):
            dic2 = {}
            for j in range(len(s1)):
                if s2[i+j] in dic2:
                    dic2[s2[i+j]]+=1
                else:
                    dic2[s2[i+j]]=1
            if dic1 == dic2:
                return True
        return False