class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        L = []
        for i in range(len(temperatures)):
            if i == len(temperatures)-1:
                L.append(0)
            else:
                j = i+1
                a = 0
                while temperatures[j] <= temperatures[i] and j < len(temperatures)-1:
                    j += 1
                    a += 1
                if temperatures[j] > temperatures[i]:
                    a += 1
                else:
                    a = 0
                L.append(a)
        return L                
        