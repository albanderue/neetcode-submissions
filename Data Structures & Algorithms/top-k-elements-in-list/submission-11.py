class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = {}
        for i in nums:
            if i in dic :
                dic[i] += 1
            else:
                dic[i] = 1
        dic_sorted = dict(sorted(dic.items(), key=lambda x: x[1], reverse = True))
        L = [cle for i, cle in enumerate(dic_sorted) if i < k]
        return L